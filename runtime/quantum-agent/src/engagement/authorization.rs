//! Canonical operator RoE validation shared by local clients.
//!
//! This validates the reviewed document bytes without granting execution or
//! rewriting the authorization payload.

use serde_json::{Map, Value};

pub const MAX_ROE_BYTES: usize = 1_048_576;

#[derive(Debug, Clone)]
pub struct OperatorRoe {
    pub document: Value,
    pub engagement_name: String,
    pub authorization_reference: String,
    pub in_scope: Vec<String>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct OperatorRoeError(pub String);

impl std::fmt::Display for OperatorRoeError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.write_str(&self.0)
    }
}

impl std::error::Error for OperatorRoeError {}

fn invalid(detail: impl Into<String>) -> OperatorRoeError {
    OperatorRoeError(format!("Invalid RoE: {}", detail.into()))
}

fn required_string(object: &Map<String, Value>, key: &str) -> Result<String, OperatorRoeError> {
    object
        .get(key)
        .and_then(Value::as_str)
        .map(str::to_owned)
        .ok_or_else(|| invalid(format!("{key}: field required")))
}

fn optional_string(object: &Map<String, Value>, key: &str) -> Result<String, OperatorRoeError> {
    match object.get(key) {
        None => Ok(String::new()),
        Some(Value::String(value)) => Ok(value.clone()),
        Some(_) => Err(invalid(format!("{key}: Input should be a valid string"))),
    }
}

fn string_list(object: &Map<String, Value>, key: &str) -> Result<Vec<String>, OperatorRoeError> {
    match object.get(key) {
        None => Ok(Vec::new()),
        Some(Value::Array(items)) => items
            .iter()
            .map(|item| {
                item.as_str()
                    .map(str::to_owned)
                    .ok_or_else(|| invalid(format!("{key}: Input should be a valid string")))
            })
            .collect(),
        Some(_) => Err(invalid(format!("{key}: Input should be a valid list"))),
    }
}

fn scope_entries(object: &Map<String, Value>, key: &str) -> Result<Vec<Value>, OperatorRoeError> {
    match object.get(key) {
        None => Ok(Vec::new()),
        Some(Value::Array(items)) => {
            for (index, item) in items.iter().enumerate() {
                let Some(entry) = item.as_object() else {
                    return Err(invalid(format!(
                        "{key}.{index}: Input should be a valid dictionary"
                    )));
                };
                required_string(entry, "target")
                    .map_err(|_| invalid(format!("{key}.{index}.target: field required")))?;
                required_string(entry, "type")
                    .map_err(|_| invalid(format!("{key}.{index}.type: field required")))?;
            }
            Ok(items.clone())
        }
        Some(_) => Err(invalid(format!("{key}: Input should be a valid list"))),
    }
}

pub fn validate_operator_roe(payload: &[u8]) -> Result<OperatorRoe, OperatorRoeError> {
    if payload.len() > MAX_ROE_BYTES {
        return Err(OperatorRoeError(
            "RoE exceeds the 1 MiB document limit.".into(),
        ));
    }
    let document: Value =
        serde_json::from_slice(payload).map_err(|error| invalid(format!("document: {error}")))?;
    let Some(object) = document.as_object() else {
        return Err(invalid("document: Input should be a valid dictionary"));
    };

    let engagement_name = required_string(object, "engagement_name")?;
    let _client = required_string(object, "client")?;
    let _start_date = required_string(object, "start_date")?;
    let _end_date = required_string(object, "end_date")?;
    let engagement_type = required_string(object, "engagement_type")?;
    if !matches!(
        engagement_type.as_str(),
        "external" | "internal" | "hybrid" | "assumed-breach" | "physical"
    ) {
        return Err(invalid(
            "engagement_type: Input should be 'external', 'internal', 'hybrid', 'assumed-breach' or 'physical'",
        ));
    }
    let _testing_window = required_string(object, "testing_window")?;
    let authorization_reference = optional_string(object, "authorization_reference")?;
    let in_scope_entries = scope_entries(object, "in_scope")?;
    let _out_of_scope = scope_entries(object, "out_of_scope")?;
    let _prohibited = string_list(object, "prohibited_actions")?;
    let _permitted = string_list(object, "permitted_actions")?;
    if object
        .get("escalation_contacts")
        .is_some_and(|contacts| !contacts.is_array())
    {
        return Err(invalid("escalation_contacts: Input should be a valid list"));
    }
    if object
        .get("cleanup_required")
        .is_some_and(|value| !value.is_boolean())
    {
        return Err(invalid("cleanup_required: Input should be a valid boolean"));
    }
    for key in [
        "incident_procedure",
        "data_handling",
        "version",
        "last_updated",
    ] {
        if object.get(key).is_some_and(|value| !value.is_string()) {
            return Err(invalid(format!("{key}: Input should be a valid string")));
        }
    }

    if engagement_name.trim().is_empty() || authorization_reference.trim().is_empty() {
        return Err(OperatorRoeError(
            "RoE requires a non-empty engagement_name and authorization_reference.".into(),
        ));
    }
    let in_scope = in_scope_entries
        .iter()
        .filter_map(|entry| entry.get("target").and_then(Value::as_str))
        .map(str::to_owned)
        .collect::<Vec<_>>();
    if in_scope.is_empty() || in_scope.iter().any(|target| target.trim().is_empty()) {
        return Err(OperatorRoeError(
            "RoE requires at least one non-empty in_scope target.".into(),
        ));
    }
    Ok(OperatorRoe {
        document,
        engagement_name,
        authorization_reference,
        in_scope,
    })
}

#[cfg(test)]
mod tests {
    use serde_json::json;

    use super::*;

    fn valid_document() -> Value {
        json!({
            "engagement_name": "eng-1",
            "client": "Acme",
            "start_date": "2026-01-01",
            "end_date": "2026-01-07",
            "engagement_type": "external",
            "testing_window": "Mon-Fri 09:00-18:00",
            "authorization_reference": "AUTH-42",
            "in_scope": [{"target": "example.test", "type": "domain"}]
        })
    }

    #[test]
    fn accepts_valid_operator_roe() {
        let payload = serde_json::to_vec(&valid_document()).unwrap();
        let parsed = validate_operator_roe(&payload).unwrap();
        assert_eq!(parsed.engagement_name, "eng-1");
        assert_eq!(parsed.authorization_reference, "AUTH-42");
        assert_eq!(parsed.in_scope, vec!["example.test"]);
    }

    #[test]
    fn rejects_oversized_document() {
        let payload = vec![b' '; MAX_ROE_BYTES + 1];
        let error = validate_operator_roe(&payload).unwrap_err();
        assert_eq!(error.0, "RoE exceeds the 1 MiB document limit.");
    }

    #[test]
    fn rejects_missing_authorization_reference() {
        let mut doc = valid_document();
        doc["authorization_reference"] = json!("  ");
        let error = validate_operator_roe(&serde_json::to_vec(&doc).unwrap()).unwrap_err();
        assert!(error.0.contains("authorization_reference"));
    }

    #[test]
    fn rejects_empty_in_scope() {
        let mut doc = valid_document();
        doc["in_scope"] = json!([]);
        let error = validate_operator_roe(&serde_json::to_vec(&doc).unwrap()).unwrap_err();
        assert!(error.0.contains("in_scope"));
    }

    #[test]
    fn rejects_invalid_json() {
        let error = validate_operator_roe(b"<html>").unwrap_err();
        assert!(error.0.starts_with("Invalid RoE:"));
    }
}
