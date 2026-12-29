# HU6 software identification and projection evidence

Use one record per head unit and software build. Leave unknown fields blank. Do not attach backups, logs, full diagnostic reports, screenshots with identifying details, VINs, account names, keys or serial numbers.

| Field | Observation | Source and date |
| --- | --- | --- |
| Vehicle series and display size | | |
| Region as reported by HU6 | | |
| API level as displayed | | |
| HU6 software part numbers and versions | | |
| Full build string | | |
| FreshUp designation, if explicitly documented | | |
| Evidence linking FreshUp to this build | | |
| Platform and connection (wired, wireless, adapter) | | |
| Panel resolution | | |
| Visible projection window | | |
| Negotiated stream resolution, if measured | | |
| Same unit and software before and after? | | |
| RemoteUI comparison (identical, changed, unknown) | | |
| CarPlay configuration comparison | | |
| CarPlay library comparison | | |
| Touch alignment and visible map coverage at fixed zoom | | |

## Review criteria

- Record API level separately from FreshUp. Do not infer FreshUp from 081, model year, screen size or a desktop application version.
- Distinguish a software package offered for installation from an installed version recorded by the unit.
- Mark script descriptions as proposed behavior. A file difference does not demonstrate a working projection session.
- A full-width display can result from scaling. Record negotiated stream dimensions only when directly observed.
- Keep third-party scripts and conversation exports out of the report. Share only your own reviewed observations.

[RemoteUI evidence review](https://github.com/time4cs/mercedes-ntg6-hu6-research/blob/main/research/remoteui-and-config.md#api-081-evidence-review) · [Community observations](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/16)
