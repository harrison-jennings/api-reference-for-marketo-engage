# CloneAppDataDTO

**Type:** `object`

Destination of the cloned asset. Must include at least one of folderId or workspaceId (or, for emails, programId). When workspaceId is provided together with folderId or programId, it must match the workspace of that folder or program.

## Properties

| Property | Type | Required | Description | Constraints |
|---|---|:---:|---|---|
| `folderId` | string | No | Destination folder id. |  |
| `programId` | string | No | Destination program id. Applies to emails only. |  |
| `workspaceId` | string | No | Destination workspace id. |  |

## Generated example

```json
{
  "folderId": "123",
  "programId": "123",
  "workspaceId": "123"
}
```

## Source

Generated from [`swagger-asset.json`](https://raw.githubusercontent.com/AdobeDocs/marketo-apis/main/static/swagger-asset.json).
