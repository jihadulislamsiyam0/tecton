//! Creation-time RoE materialization for every engagement surface.
//!
//! The workspace path is supplied by the caller (resolved from the same
//! binding contract the runtime uses); this module writes `plan/roe.json`
//! atomically, never overwrites an existing reviewed document, and fails
//! closed when no enforceable in-scope target can be derived.

use std::fs;
use std::io::Write;
use std::path::Path;
use std::time::{SystemTime, UNIX_EPOCH};

use serde_json::{Value, json};

use crate::engagement::passive_discovery::{expand_targets, expand_targets_with_fetcher};
use crate::engagement::scope::normalize_scope;

pub fn build_engagement_roe(
    engagement_name: &str,
    targets: &[String],
    out_of_scope: &[String],
) -> Result<Value, String> {
    let normalized = normalize_scope(targets, out_of_scope)
        .map_err(|_| "engagement RoE requires at least one in-scope target".to_owned())?;
    if normalized.in_scope.is_empty() {
        return Err("engagement RoE requires at least one in-scope target".into());
    }
    Ok(json!({
        "engagement_name": engagement_name,
        "machine_enforcement": {
            "in_scope": normalized.in_scope,
            "out_of_scope": normalized.out_of_scope,
        }
    }))
}

fn write_roe(workspace_path: &str, roe: &Value) -> Result<bool, String> {
    let plan = Path::new(workspace_path).join("plan");
    fs::create_dir_all(&plan).map_err(|error| format!("create plan dir: {error}"))?;
    let destination = plan.join("roe.json");
    if fs::symlink_metadata(&destination).is_ok_and(|metadata| metadata.file_type().is_symlink()) {
        return Err("plan/roe.json must not be a symlink.".into());
    }
    if destination.exists() {
        return Ok(false);
    }
    let payload = serde_json::to_vec_pretty(roe)
        .map_err(|error| format!("encode engagement RoE: {error}"))?;
    let stamp = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .map_or(0, |duration| duration.as_nanos());
    let staged = plan.join(format!(".roe-{}-{stamp}.tmp", std::process::id()));
    let write_result = (|| -> Result<(), String> {
        let mut file = fs::File::create(&staged).map_err(|error| error.to_string())?;
        file.write_all(&payload)
            .map_err(|error| error.to_string())?;
        file.sync_all().map_err(|error| error.to_string())?;
        drop(file);
        fs::rename(&staged, &destination).map_err(|error| error.to_string())
    })();
    if write_result.is_err() {
        let _ = fs::remove_file(&staged);
    }
    write_result?;
    Ok(true)
}

pub fn materialize_engagement_roe_with_fetcher<F>(
    engagement_name: &str,
    targets: &[String],
    out_of_scope: &[String],
    workspace_path: &str,
    fetch: F,
) -> Result<bool, String>
where
    F: FnMut(&str) -> Result<String, String>,
{
    let expanded = expand_targets_with_fetcher(targets, fetch);
    let roe = build_engagement_roe(engagement_name, &expanded, out_of_scope)?;
    write_roe(workspace_path, &roe)
}

pub async fn materialize_engagement_roe(
    engagement_name: &str,
    targets: &[String],
    out_of_scope: &[String],
    workspace_path: &str,
) -> Result<bool, String> {
    let expanded = expand_targets(targets).await;
    let roe = build_engagement_roe(engagement_name, &expanded, out_of_scope)?;
    write_roe(workspace_path, &roe)
}

#[cfg(test)]
mod tests {
    use serde_json::{Value, json};

    use super::*;

    fn workspace() -> tempfile::TempDir {
        tempfile::tempdir().unwrap()
    }

    fn no_discovery(_: &str) -> Result<String, String> {
        Ok("[]".into())
    }

    fn static_ct(hosts: &str) -> impl FnMut(&str) -> Result<String, String> {
        let body = format!(r#"[{{"name_value":"{hosts}"}}]"#);
        move |_| Ok(body.clone())
    }

    fn read_roe(path: &Path) -> Value {
        serde_json::from_slice(&fs::read(path.join("plan/roe.json")).unwrap()).unwrap()
    }

    #[test]
    fn writes_always_enforced_roe() {
        let ws = workspace();
        materialize_engagement_roe_with_fetcher(
            "eng1",
            &["elice.io".into()],
            &[],
            ws.path().to_str().unwrap(),
            no_discovery,
        )
        .unwrap();
        let roe = read_roe(ws.path());
        assert_eq!(roe["engagement_name"], "eng1");
        assert_eq!(roe["machine_enforcement"]["in_scope"], json!(["elice.io"]));
    }

    #[test]
    fn fails_closed_on_empty_scope() {
        let ws = workspace();
        let error = materialize_engagement_roe_with_fetcher(
            "eng2",
            &["  ".into()],
            &[],
            ws.path().to_str().unwrap(),
            no_discovery,
        )
        .unwrap_err();
        assert!(error.contains("in-scope"));
        assert!(!ws.path().join("plan/roe.json").exists());
    }

    #[test]
    fn never_overwrites_existing_roe() {
        let ws = workspace();
        fs::create_dir_all(ws.path().join("plan")).unwrap();
        fs::write(ws.path().join("plan/roe.json"), r#"{"reviewed":true}"#).unwrap();
        let written = materialize_engagement_roe_with_fetcher(
            "eng3",
            &["elice.io".into()],
            &[],
            ws.path().to_str().unwrap(),
            no_discovery,
        )
        .unwrap();
        assert!(!written);
        assert_eq!(
            fs::read_to_string(ws.path().join("plan/roe.json")).unwrap(),
            r#"{"reviewed":true}"#
        );
    }

    #[test]
    fn passive_discovery_enriches_in_scope() {
        let ws = workspace();
        materialize_engagement_roe_with_fetcher(
            "eng4",
            &["elice.io".into()],
            &[],
            ws.path().to_str().unwrap(),
            static_ct("app.elice.io\\nevil.com"),
        )
        .unwrap();
        let roe = read_roe(ws.path());
        assert_eq!(
            roe["machine_enforcement"]["in_scope"],
            json!(["elice.io", "app.elice.io"])
        );
    }

    #[test]
    fn wildcard_keeps_only_single_label_discovery() {
        let ws = workspace();
        materialize_engagement_roe_with_fetcher(
            "eng5",
            &["*.elice.io".into()],
            &[],
            ws.path().to_str().unwrap(),
            static_ct("app.elice.io\\ndeep.app.elice.io\\nelice.io"),
        )
        .unwrap();
        let roe = read_roe(ws.path());
        assert_eq!(
            roe["machine_enforcement"]["in_scope"],
            json!(["*.elice.io", "app.elice.io"])
        );
    }

    #[cfg(unix)]
    #[test]
    fn rejects_symlink_destination() {
        let ws = workspace();
        fs::create_dir_all(ws.path().join("plan")).unwrap();
        let target = ws.path().join("reviewed.json");
        fs::write(&target, "{}").unwrap();
        std::os::unix::fs::symlink(&target, ws.path().join("plan/roe.json")).unwrap();
        let error = materialize_engagement_roe_with_fetcher(
            "eng6",
            &["elice.io".into()],
            &[],
            ws.path().to_str().unwrap(),
            no_discovery,
        )
        .unwrap_err();
        assert!(error.contains("symlink"));
    }
}
