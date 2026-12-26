# UpdateSmartCampaignRequest

**Type:** `object`

## Properties

| Property | Type | Required | Description | Constraints |
|---|---|:---:|---|---|
| `description` | string | No | Description of the smart campaign |  |
| `folder` | [`Folder`](./folder.md) | No | New parent folder, with members 'id' and 'type', where 'type' is 'Folder' or 'Program' |  |
| `maxMembers` | integer (int32) | No | Smart campaign membership limit. Nonnegative values update the limit; negative values leave the existing value unchanged |  |
| `name` | string | No | Name of the smart campaign |  |
| `qualificationRuleInterval` | string | No | Number of qualificationRuleUnit units before a person can run through the campaign again. Supply a numeric string, for example '1'. Used when qualificationRuleType is 'interval' |  |
| `qualificationRuleType` | string | No | How often a person can run through the campaign: once ('once'), every time ('any'), or after a specified interval ('interval'). For 'interval', qualificationRuleInterval and qualificationRuleUnit must be supplied or already configured | enum: once, any, interval |
| `qualificationRuleUnit` | string | No | Unit of the qualification interval. Used when qualificationRuleType is 'interval' | enum: hour, day, week, month |

## Generated example

```json
{
  "description": "string",
  "folder": {
    "id": 123,
    "type": "Folder"
  },
  "maxMembers": 123,
  "name": "Example name",
  "qualificationRuleInterval": "string",
  "qualificationRuleType": "once",
  "qualificationRuleUnit": "hour"
}
```

## Referenced models

- [`Folder`](./folder.md)

## Source

Generated from [`swagger-asset.json`](https://raw.githubusercontent.com/AdobeDocs/marketo-apis/main/static/swagger-asset.json).
