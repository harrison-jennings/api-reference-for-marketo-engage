# CloneNewAsset

**Type:** `object`

## Properties

| Property | Type | Required | Description | Constraints |
|---|---|:---:|---|---|
| `name` | string | Yes |  |  |
| `description` | string | No |  |  |
| `appData` | [`CloneAppDataDTO`](./cloneappdatadto.md) | Yes |  |  |

## Generated example

```json
{
  "name": "Example name",
  "description": "string",
  "appData": {
    "folderId": "123",
    "programId": "123",
    "workspaceId": "123"
  }
}
```

## Referenced models

- [`CloneAppDataDTO`](./cloneappdatadto.md)

## Source

Generated from [`swagger-asset.json`](https://raw.githubusercontent.com/AdobeDocs/marketo-apis/main/static/swagger-asset.json).
