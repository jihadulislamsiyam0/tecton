//! Passive in-scope discovery from public Certificate Transparency logs.
//!
//! Discovery is best-effort and root-filtered: a discovered hostname is kept
//! only when it equals or is a subdomain of the authorized root. Failures
//! degrade to the operator-provided targets.

use std::collections::{BTreeMap, HashSet};
use std::net::IpAddr;

use serde_json::Value;

use crate::engagement::scope::normalize_target;

const MAX_DISCOVERED: usize = 500;

fn is_plain_hostname(target: &str) -> bool {
    if target.is_empty()
        || target.contains(['*', '?', '/'])
        || target.contains("://")
        || target.parse::<IpAddr>().is_ok()
    {
        return false;
    }
    target.contains('.')
}

pub fn wildcard_base_domain(pattern: &str) -> Option<String> {
    let value = pattern.trim();
    let base = value
        .strip_prefix("*.")?
        .trim_end_matches('.')
        .to_ascii_lowercase();
    if base.is_empty() || base.contains(['*', '?', ':', '/']) {
        return None;
    }
    if base.split('.').any(str::is_empty) {
        return None;
    }
    Some(base)
}

fn matches_domain_glob(pattern: &str, candidate: &str) -> bool {
    let p = pattern.to_ascii_lowercase().into_bytes();
    let c = candidate.to_ascii_lowercase().into_bytes();
    let mut memo = BTreeMap::new();
    fn go(
        p: &[u8],
        c: &[u8],
        pi: usize,
        ci: usize,
        memo: &mut BTreeMap<(usize, usize), bool>,
    ) -> bool {
        if let Some(hit) = memo.get(&(pi, ci)) {
            return *hit;
        }
        let result = if pi == p.len() {
            ci == c.len()
        } else if p[pi] == b'*' {
            let mut matched = false;
            let mut k = ci;
            while k < c.len() && c[k] != b'.' {
                k += 1;
                if go(p, c, pi + 1, k, memo) {
                    matched = true;
                    break;
                }
            }
            matched
        } else if p[pi] == b'?' {
            ci < c.len() && c[ci] != b'.' && go(p, c, pi + 1, ci + 1, memo)
        } else {
            ci < c.len() && p[pi] == c[ci] && go(p, c, pi + 1, ci + 1, memo)
        };
        memo.insert((pi, ci), result);
        result
    }
    go(&p, &c, 0, 0, &mut memo)
}

pub fn parse_crtsh_body(body: &str, root: &str, max_discovered: usize) -> Vec<String> {
    let Ok(entries) = serde_json::from_str::<Value>(body) else {
        return Vec::new();
    };
    let Some(items) = entries.as_array() else {
        return Vec::new();
    };
    let root = root
        .trim()
        .to_ascii_lowercase()
        .trim_end_matches('.')
        .to_owned();
    let suffix = format!(".{root}");
    let mut found = Vec::new();
    let mut seen = HashSet::new();
    for item in items {
        let Some(entry) = item.as_object() else {
            continue;
        };
        let Some(name_value) = entry.get("name_value").and_then(Value::as_str) else {
            continue;
        };
        for name in name_value.lines() {
            let host = name
                .trim()
                .trim_start_matches(['*', '.'])
                .to_ascii_lowercase()
                .trim_end_matches('.')
                .to_owned();
            if host.is_empty() || host.contains('*') {
                continue;
            }
            if (host == root || host.ends_with(&suffix)) && seen.insert(host.clone()) {
                found.push(host);
                if found.len() >= max_discovered {
                    return found;
                }
            }
        }
    }
    found
}

pub fn discover_subdomains_with_fetcher<F>(root: &str, fetch: F) -> Vec<String>
where
    F: FnOnce(&str) -> Result<String, String>,
{
    let root = root
        .trim()
        .to_ascii_lowercase()
        .trim_end_matches('.')
        .to_owned();
    if !is_plain_hostname(&root) {
        return Vec::new();
    }
    let url = format!("https://crt.sh/?q=.{root}&output=json");
    match fetch(&url) {
        Ok(body) => parse_crtsh_body(&body, &root, MAX_DISCOVERED),
        Err(_) => Vec::new(),
    }
}

pub fn expand_targets_with_fetcher<F>(targets: &[String], mut fetch: F) -> Vec<String>
where
    F: FnMut(&str) -> Result<String, String>,
{
    let mut out = Vec::new();
    let mut seen = HashSet::new();
    let mut fragments = Vec::new();
    for target in targets {
        for part in target.split(|ch: char| ch == ',' || ch.is_whitespace()) {
            if !part.is_empty() {
                fragments.push(part.to_owned());
            }
        }
    }
    for fragment in &fragments {
        if seen.insert(fragment.clone()) {
            out.push(fragment.clone());
        }
    }
    for fragment in &fragments {
        let Ok(candidate) = normalize_target(fragment) else {
            continue;
        };
        let root = if is_plain_hostname(&candidate) {
            Some(candidate.clone())
        } else {
            wildcard_base_domain(&candidate)
        };
        let Some(root) = root else {
            continue;
        };
        for host in discover_subdomains_with_fetcher(&root, |url| fetch(url)) {
            if wildcard_base_domain(&candidate).is_some() && !matches_domain_glob(&candidate, &host)
            {
                continue;
            }
            if seen.insert(host.clone()) {
                out.push(host);
            }
        }
    }
    out
}

async fn fetch_crtsh(client: &reqwest::Client, url: &str) -> Result<String, String> {
    let response = client
        .get(url)
        .header("User-Agent", "tecton-roe/1")
        .send()
        .await
        .map_err(|error| error.to_string())?;
    response.text().await.map_err(|error| error.to_string())
}

pub async fn discover_subdomains(root: &str) -> Vec<String> {
    let root = root
        .trim()
        .to_ascii_lowercase()
        .trim_end_matches('.')
        .to_owned();
    if !is_plain_hostname(&root) {
        return Vec::new();
    }
    let url = format!("https://crt.sh/?q=.{root}&output=json");
    let Ok(client) = reqwest::Client::builder()
        .timeout(std::time::Duration::from_secs(15))
        .build()
    else {
        return Vec::new();
    };
    match fetch_crtsh(&client, &url).await {
        Ok(body) => parse_crtsh_body(&body, &root, MAX_DISCOVERED),
        Err(_) => Vec::new(),
    }
}

pub async fn expand_targets(targets: &[String]) -> Vec<String> {
    let mut fragments = Vec::new();
    for target in targets {
        for part in target.split(|ch: char| ch == ',' || ch.is_whitespace()) {
            if !part.is_empty() {
                fragments.push(part.to_owned());
            }
        }
    }
    let mut responses = BTreeMap::new();
    let Ok(client) = reqwest::Client::builder()
        .timeout(std::time::Duration::from_secs(15))
        .build()
    else {
        let mut out = Vec::new();
        let mut seen = HashSet::new();
        for fragment in fragments {
            if seen.insert(fragment.clone()) {
                out.push(fragment);
            }
        }
        return out;
    };
    let mut roots = Vec::new();
    for fragment in &fragments {
        if let Ok(candidate) = normalize_target(fragment) {
            let root = if is_plain_hostname(&candidate) {
                Some(candidate)
            } else {
                wildcard_base_domain(&candidate)
            };
            if let Some(root) = root
                && !roots.contains(&root)
            {
                roots.push(root);
            }
        }
    }
    for root in roots {
        let url = format!("https://crt.sh/?q=.{root}&output=json");
        let body = fetch_crtsh(&client, &url)
            .await
            .unwrap_or_else(|_| "[]".into());
        responses.insert(root, body);
    }
    expand_targets_with_fetcher(&fragments, |url| {
        for (root, body) in &responses {
            if url.contains(&format!(".{root}&")) {
                return Ok(body.clone());
            }
        }
        Ok("[]".into())
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    const BODY: &str =
        r#"[{"name_value":"app.elice.io\nAPP.Elice.io\nelice.io\nevil.com\n*.elice.io"}]"#;

    #[test]
    fn discovery_filters_to_root_and_dedupes() {
        assert_eq!(
            parse_crtsh_body(BODY, "elice.io", MAX_DISCOVERED),
            vec!["app.elice.io", "elice.io"]
        );
    }

    #[test]
    fn discovery_graceful_on_fetch_failure() {
        let found = discover_subdomains_with_fetcher("elice.io", |_| Err("offline".into()));
        assert!(found.is_empty());
    }

    #[test]
    fn discovery_skips_non_hostname_roots() {
        for root in ["*.elice.io", "10.0.0.0/24", ""] {
            assert!(discover_subdomains_with_fetcher(root, |_| Ok("[]".into())).is_empty());
        }
    }

    #[test]
    fn expand_keeps_operator_targets_first_and_enriches() {
        let out = expand_targets_with_fetcher(&["elice.io".into(), "10.0.0.0/24".into()], |_| {
            Ok(r#"[{"name_value":"app.elice.io"}]"#.into())
        });
        assert_eq!(out, vec!["elice.io", "10.0.0.0/24", "app.elice.io"]);
    }

    #[test]
    fn expand_discovers_wildcard_base_one_label() {
        let out = expand_targets_with_fetcher(&["*.elice.io".into()], |_| {
            Ok(r#"[{"name_value":"app.elice.io\ndeep.app.elice.io\nelice.io"}]"#.into())
        });
        assert_eq!(out, vec!["*.elice.io", "app.elice.io"]);
    }

    #[test]
    fn expand_splits_embedded_targets() {
        let out = expand_targets_with_fetcher(&["elice.io, api.elice.io".into()], |_| {
            Ok(r#"[{"name_value":"app.elice.io"}]"#.into())
        });
        assert_eq!(out, vec!["elice.io", "api.elice.io", "app.elice.io"]);
    }

    #[test]
    fn expand_graceful_failure_keeps_targets() {
        let out = expand_targets_with_fetcher(&["elice.io".into()], |_| Err("offline".into()));
        assert_eq!(out, vec!["elice.io"]);
    }
}
