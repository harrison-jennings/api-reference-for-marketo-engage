# CustomActivityInput

**Type:** `object`

## Properties

| Property | Type | Required | Description | Constraints |
|---|---|:---:|---|---|
| `activityDate` | string | Yes | Datetime of the activity |  |
| `activityTypeId` | integer (int32) | Yes | Id of the activity type |  |
| `attributes` | array of object | Yes | List of secondary attributes, identified by API name |  |
| `leadId` | integer (int64) | Yes | Id of the lead associated to the activity |  |
| `primaryAttributeValue` | string | Yes | Value of the primary attribute |  |

## Generated example

```json
{
  "activityDate": "string",
  "activityTypeId": 123,
  "attributes": [
    {
      "apiName": "Example name",
      "value": "string"
    }
  ],
  "leadId": 123,
  "primaryAttributeValue": "string"
}
```

## Source

Generated from [`swagger-mapi.json`](https://raw.githubusercontent.com/AdobeDocs/marketo-apis/main/static/swagger-mapi.json).
