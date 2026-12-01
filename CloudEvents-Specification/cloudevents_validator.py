#!/usr/bin/env python3

import json
import re
from typing import Dict, Optional, Any

class CloudEventValidator:
    """Validator for CloudEvents specification v1.0"""

    REQUIRED_ATTRIBUTES = ['specversion', 'type', 'source', 'id']
    OPTIONAL_ATTRIBUTES = ['time', 'datacontenttype', 'dataschema', 'subject', 'data']

    def __init__(self):
        self.errors = []
        self.warnings = []

    def validate(self, event: Dict[str, Any]) -> bool:
        """Validate a CloudEvent dict against the specification"""
        self.errors = []
        self.warnings = []

        self._validate_required_attributes(event)
        self._validate_specversion(event.get('specversion'))
        self._validate_type(event.get('type'))
        self._validate_source(event.get('source'))
        self._validate_id(event.get('id'))
        self._validate_time(event.get('time'))
        self._validate_datacontenttype(event.get('datacontenttype'))
        self._validate_subject(event.get('subject'))
        self._check_unknown_attributes(event)

        return len(self.errors) == 0

    def _validate_required_attributes(self, event: Dict[str, Any]):
        for attr in self.REQUIRED_ATTRIBUTES:
            if attr not in event:
                self.errors.append(f"Missing required attribute: {attr}")
            elif event[attr] is None or event[attr] == "":
                self.errors.append(f"Required attribute '{attr}' cannot be empty")

    def _validate_specversion(self, specversion: Optional[str]):
        if specversion is None:
            return
        if not isinstance(specversion, str):
            self.errors.append("specversion must be a string")
            return
        if specversion != "1.0":
            self.warnings.append(f"Unsupported specversion: {specversion}. Expected: 1.0")

    def _validate_type(self, event_type: Optional[str]):
        if event_type is None:
            return
        if not isinstance(event_type, str):
            self.errors.append("type must be a string")
            return
        if len(event_type) == 0:
            self.errors.append("type cannot be empty")
        if not re.match(r'^[a-zA-Z0-9\-\.]+$', event_type):
            self.warnings.append("type should follow reverse-DNS notation")

    def _validate_source(self, source: Optional[str]):
        if source is None:
            return
        if not isinstance(source, str):
            self.errors.append("source must be a string")
            return
        if len(source) == 0:
            self.errors.append("source cannot be empty")

    def _validate_id(self, event_id: Optional[str]):
        if event_id is None:
            return
        if not isinstance(event_id, str):
            self.errors.append("id must be a string")
            return
        if len(event_id) == 0:
            self.errors.append("id cannot be empty")

    def _validate_time(self, time: Optional[str]):
        if time is None:
            return
        if not isinstance(time, str):
            self.errors.append("time must be a string")
            return
        if not re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})$', time):
            self.errors.append("time must be in RFC3339 format")

    def _validate_datacontenttype(self, datacontenttype: Optional[str]):
        if datacontenttype is None:
            return
        if not isinstance(datacontenttype, str):
            self.errors.append("datacontenttype must be a string")
            return
        if not re.match(r'^[a-zA-Z0-9][a-zA-Z0-9!#$&\-\^_]*\/[a-zA-Z0-9][a-zA-Z0-9!#$&\-\^_]*$', datacontenttype):
            self.warnings.append("datacontenttype should be a valid MIME type")

    def _validate_subject(self, subject: Optional[str]):
        if subject is None:
            return
        if not isinstance(subject, str):
            self.errors.append("subject must be a string")

    def _check_unknown_attributes(self, event: Dict[str, Any]):
        known_attributes = self.REQUIRED_ATTRIBUTES + self.OPTIONAL_ATTRIBUTES
        for attr in event.keys():
            if attr not in known_attributes and not attr.startswith('x-'):
                self.warnings.append(f"Unknown attribute: {attr}")

    def get_validation_report(self) -> str:
        report = []
        if self.errors:
            report.append("ERRORS:")
            for error in self.errors:
                report.append(f"  - {error}")
        if self.warnings:
            report.append("WARNINGS:")
            for warning in self.warnings:
                report.append(f"  - {warning}")
        if not self.errors and not self.warnings:
            report.append("CloudEvent is valid!")
        return "\n".join(report)


def main():
    validator = CloudEventValidator()

    test_cases = [
        {
            "name": "Valid CloudEvent",
            "event": {
                "specversion": "1.0",
                "type": "com.example.user.created",
                "source": "user-service",
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "time": "2023-08-17T10:00:00Z",
                "datacontenttype": "application/json",
                "subject": "user/123",
                "data": {"userId": "123", "username": "johndoe"}
            }
        },
        {
            "name": "Missing required attributes",
            "event": {
                "specversion": "1.0",
                "type": "com.example.user.created"
            }
        },
        {
            "name": "Invalid time format",
            "event": {
                "specversion": "1.0",
                "type": "com.example.user.created",
                "source": "user-service",
                "id": "123",
                "time": "invalid-time-format"
            }
        },
        {
            "name": "Unknown and extension attributes",
            "event": {
                "specversion": "1.0",
                "type": "com.example.user.created",
                "source": "user-service",
                "id": "123",
                "customAttribute": "value",
                "x-custom": "extension"
            }
        }
    ]

    print("=== CloudEvents Validation Tests ===\n")

    for i, test_case in enumerate(test_cases, 1):
        print(f"Test {i}: {test_case['name']}")
        print("-" * 40)

        is_valid = validator.validate(test_case['event'])

        print(f"Event: {json.dumps(test_case['event'], indent=2)}")
        print(f"\nValidation Result: {'VALID' if is_valid else 'INVALID'}")
        print(validator.get_validation_report())
        print("\n" + "=" * 50 + "\n")


if __name__ == "__main__":
    main()
