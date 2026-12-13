# Clone Email Template

**Method:** `POST`  
**Path:** `/rest/asset/v2/emailtemplate/clone`  
**Tag:** Email Templates (New)  
**Operation ID:** `cloneContentUsingPOST_emailtemplate`  

Clones an existing email template. Required Permissions: Read-Write Assets in both the source email template's workspace and the destination workspace.

## Formats

- **Request:** `application/json`
- **Response:** `application/json`

## Request

### Header parameters

| Name | Type | Required | Description | Constraints |
|---|---|:---:|---|---|
| `x-app-type` | string | Yes | Application type header | enum: marketo |

### Request body

**Name:** `cloneAssetRequest`  
**Required:** Yes  
**Schema:** [`CloneAssetRequest`](../models/cloneassetrequest.md)

cloneAssetRequest

#### Generated example

```json
{
  "assetId": "123",
  "newAsset": {
    "name": "Example name",
    "description": "string",
    "appData": {
      "folderId": "123",
      "programId": "123",
      "workspaceId": "123"
    }
  }
}
```

### Referenced models

- [`CloneAssetRequest`](../models/cloneassetrequest.md)

### Example request

```http
POST {{base_url}}/rest/asset/v2/emailtemplate/clone
x-app-type: marketo
Content-Type: application/json
Accept: application/json

{
  "assetId": "123",
  "newAsset": {
    "name": "Example name",
    "description": "string",
    "appData": {
      "folderId": "123",
      "programId": "123",
      "workspaceId": "123"
    }
  }
}
```

## Responses

### 200 — OK

**Schema:** [`EmailTemplateNewResponse`](../models/emailtemplatenewresponse.md)

#### Generated example

```json
{
  "success": true,
  "requestId": "123",
  "result": [
    {
      "id": "123",
      "name": "Example name",
      "description": "string",
      "appType": "string",
      "metadata": {
        "createdBy": "string",
        "createdAt": "string",
        "createdById": "123",
        "createdByAepId": "123",
        "modifiedBy": "string",
        "modifiedAt": "string",
        "modifiedById": "123",
        "modifiedByAepId": "123"
      },
      "status": "string",
      "state": "string",
      "virtualId": "123",
      "associatedStates": [
        {
          "contentId": "123",
          "externalId": "123",
          "state": "string"
        }
      ],
      "version": 123,
      "appData": {
        "editorType": "string",
        "folderId": "123",
        "workspaceId": "123"
      },
      "externalId": "123",
      "scriptEngine": "string",
      "data": {
        "html": {
          "body": "string"
        },
        "text": {
          "body": "string",
          "syncFromHtml": true
        }
      }
    }
  ]
}
```

### Referenced models

- [`EmailTemplateNewResponse`](../models/emailtemplatenewresponse.md)

### default — Error

**Schema:** [`ErrorResponse`](../models/errorresponse.md)

#### Generated example

```json
{
  "success": true,
  "requestId": "123",
  "errors": [
    {
      "key": "string",
      "message": "string",
      "code": "string",
      "dynamicMessage": "string",
      "type": "string",
      "source": "string",
      "errorMessage": "string",
      "errorPosition": {
        "line": 123,
        "column": 123
      }
    }
  ]
}
```

### Referenced models

- [`ErrorResponse`](../models/errorresponse.md)

## Source

Generated from [`swagger-asset.json`](https://raw.githubusercontent.com/AdobeDocs/marketo-apis/main/static/swagger-asset.json).

> Generated examples are inferred from the schema. They are illustrative and may not be valid production payloads.
