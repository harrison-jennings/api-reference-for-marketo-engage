# CustomActivityRequest

**Type:** `object`

## Properties

| Property | Type | Required | Description | Constraints |
|---|---|:---:|---|---|
| `input` | array of [`CustomActivityInput`](./customactivityinput.md) | Yes | List of custom activities to insert |  |

## Generated example

```json
{
  "input": [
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
  ]
}
```

## Referenced models

- [`CustomActivityInput`](./customactivityinput.md)

## Source

Generated from [`swagger-mapi.json`](https://raw.githubusercontent.com/AdobeDocs/marketo-apis/main/static/swagger-mapi.json).
