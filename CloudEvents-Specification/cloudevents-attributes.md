# CloudEvents Required Attributes

## Required Attributes:
- **specversion**: Version of the CloudEvents specification (e.g., "1.0")
- **type**: Event type identifier, recommended in reverse-DNS style (e.g., "com.example.sampletype1")
- **source**: Identifies the context in which the event occurred (e.g., "https://example.com/source")
- **id**: Unique event identifier, unique per source (e.g., "A234-1234-1234")

## Optional Attributes:
- **time**: Event timestamp in RFC3339 format
- **datacontenttype**: Content type of the data field (e.g., "application/json")
- **dataschema**: URI reference to a schema that describes the data
- **subject**: Subject of the event in the context of the event producer
- **data**: The event payload itself
