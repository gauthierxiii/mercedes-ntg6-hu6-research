# RemoteUI and projection configuration

This note collects contributor reports about where projection layout appears to be controlled on HU6. It combines an offline static review of a Windows application with a separate live bench observation on a parked vehicle. No modification was applied to a head unit for this note, and no proprietary payload is reproduced here. Treat every path and field as a reported observation, not a verified write procedure.

## API 081 evidence review

**29 December 2026 · European HU6 (ECE) · Native Apple CarPlay**

**Compatibility with msg153 remains unverified.** We found no publicly verifiable stock RemoteUI sample tied to an exact European API 081 software build. We did not run either script or test a modified head unit. The available evidence supports investigating stream dimensions but cannot establish a working fullscreen result.

### What the recovered record shows

We reviewed the Python source and documentation in a community-supplied archive, `ntg6_full_package.zip`. Its 38 entries include a recovered conversation, code and reports. None of the individual entries was an ELF executable. The archive provides neither a matched pair of RemoteUI executables nor a documented API 081 trial. Its provenance has not been independently authenticated.

| Source | Static observation | Limit of the evidence |
| --- | --- | --- |
| `carplay_fullscreen_msg139.py` | Describes a change from a 1280 × 720 stream to 1920 × 720. | Its separate viewport stretching proposal requires an HMI frontend that the script does not implement. |
| `carplay_fullscreen_msg153.py` | Considers several possible source dimensions and includes a reporting mode. | Broader detection does not prove that the correct CarPlay profile is selected on a particular build. |
| `verification/reports/RESUMEN_FINAL.md` | The author records a RemoteUI change as applied, with testing pending. | No verified projection session establishes the negotiated dimensions, visible content or touch alignment. |

Both scripts concern RemoteUI. Neither directly edits `carplay25.ini` or `libconn_carplay.so`. This leaves open whether other implementations also change configuration files. Both calculate an output SHA-256 digest. There is no demonstrated link between that digest and [MBTools FullscreenSha256](fullscreen-state.md). The archive's QML shorthand overstates the evidence for an implemented frontend change. These observations concern Apple CarPlay only.

The [12.3-inch factory observation](firmware-compatibility.md) reports a **1280 × 708 visible window** on a 1920 × 720 panel. The **1280 × 720 stream** described in msg139 is a different quantity. The 12-pixel difference alone establishes neither cropping nor incompatibility. A fullscreen screenshot alone also cannot distinguish stretching from a wider negotiated stream.

### Public source checks

- The [CatPlay discussion](https://github.com/catplay-labs/catplay/issues/30#issuecomment-6881552471) associates RemoteUI with CarPlay geometry. The comment provides no stock sample or matched API 081 result. The recovered material may share the same source.
- We checked GitHub code and issues for RemoteUI with NTG6, HU6 and carplay25.ini, plus the visible file trees and release asset names of [CatPlay](https://github.com/catplay-labs/catplay) and [cp2cl](https://github.com/0x5e/cp2cl). No candidate met the provenance requirement. Code search does not cover every binary or attachment.
- The [Mercedes community discussion](https://www.reddit.com/r/mercedes_benz/comments/1y8odq2/mercedes_mbux_ntg6_carplay_fullscreen_selbst/) describes a need for original files. The [AutoGMT discussion](https://autogmt.com/threads/carplay-full-screen-with-ntg6.1762/) includes adapter and commercial reports. Neither provides a verified before/after comparison for msg153 on ECE API 081.

### Evidence needed to change this assessment

For an authorized stock backup, record the exact HU software build, region, API, independently confirmed FreshUp version, panel and connection mode. A stock copy alone can establish a baseline. To assess the displayed result, pair it with an authorized observation on the same unit and build, including the negotiated stream if known, measured viewport, map coverage at fixed zoom and touch alignment. Record any other changes separately.

Use [Backup Analyzer](https://time4cs.github.io/mercedes-ntg6-hu6-research/configuration-explorer.html#backup) locally and share only redacted results in [issue #16](https://github.com/time4cs/mercedes-ntg6-hu6-research/issues/16). Keep executables, hashes, backups, serial numbers and private logs local.

## A reported two-layer model

A contributor's static review suggests that the sold fullscreen change is not a single edit but two layers applied together:

1. **Configuration files** for the projected image geometry.
2. **A binary change** to the component that renders projection.

The review reports that the application orchestrates the process but delegates the binary change to an external AArch64 helper, invoked with separate modes for Apple CarPlay and Android Auto activation and deactivation. The helper itself was not available for inspection. A reference to a file or an operation cannot establish that it runs on any particular HU6 build.

## Reported filesystem locations

The following paths were reported by contributors from a live filesystem and from a static review. They describe the HU6 Linux layout, not any third-party tool.

| Path | Reported role |
| --- | --- |
| `/opt/remoteui/bin/RemoteUI` | Projection rendering component |
| `/opt/remoteui/lib/` | Projection transport and platform libraries |
| `/opt/remoteui/etc/configuration/AndroidAuto/aap.ini` | Master template for Android Auto configuration |
| `/var/opt/remoteui/configuration/AndroidAuto/aap.ini` | Runtime Android Auto configuration |
| `/var/opt/remoteui/configuration/AndroidAuto/aap39.ini` | Runtime Android Auto configuration |
| `carplay25.ini` | Apple CarPlay configuration, includes a resolution section |

Reported libraries under `/opt/remoteui/lib/`:

- `libconn_aap.so`
- `libconn_aap_transport_usb.so`
- `libconn_aap_transport_wifi.so`
- `libconn_carplay.so`

The presence of a dedicated Android Auto Wi-Fi transport library is noted. Whether wireless Android Auto is operational on these units is unverified.

## Reported Android Auto configuration fields

A static review reports the following candidate changes in the runtime Android Auto configuration. These are reported values, not a tested coding procedure. Record both the original and the modified value when observed.

| Field | Reported original | Reported modified |
| --- | --- | --- |
| `screenWidth` | 1200 or 1280 | 1920 |
| `displayWidth` | 1280 | 1920 |
| `density` | 360 | 240 |
| `actualDensity` | 300 | 200 |
| `pixelAspectRatio` | 1.5 | 1.0 |

The master template reportedly receives only the density and pixel-aspect-ratio changes, not the width changes. The application logging suggests the runtime configuration can be regenerated from the template. This raises an open question: how would a width change persist if the runtime file is regenerated from a template that never carried it?

## Reported Apple CarPlay observation

On a parked vehicle with a 12.3-inch panel, a contributor reports a panel resolution of 1920x720, a CarPlay window of 1280x708 served by the rendering component, and a separate destination resolution of 900x540 whose role is unclear. The CarPlay configuration file was present and had a recent modification date that coincided with a routine map-data update, so a timestamp alone does not establish that the file is read when projection starts.

## Reported behavioral quirks

A static review reports several inconsistencies in the sold implementation that are worth verifying independently:

- Deactivation restores the display width to 1280 but does not restore all density and pixel-aspect-ratio values.
- In one activation path, configuration changes are applied before the binary change, with no described rollback if the binary change fails.
- Fullscreen status appears to be reported by checking for `displayWidth=1920` rather than by verifying the binary.

## Firmware-specific patching hypothesis

A static review reports a routine that, when it meets an unrecognized version of the rendering component, computes a hash of that component and submits the component, its hash and the head unit serial to a server, after which the user is told to retry once a supported-version table has been updated.

If accurate, this implies the binary change is tied to known builds, binary signatures or firmware-specific offsets rather than a universal edit. The practical consequence for an open-source effort: **the same NTG6 API level does not guarantee an identical rendering binary.** Build, panel and component version should be recorded together.

## Suggested next step

The most useful offline step would be a byte-level comparison of an original rendering binary and a legitimately modified one from the **same firmware build**, to establish whether the change targets a hardcoded width, a rendering viewport, a layout constraint, a touch-coordinate mapping or something else. The repository includes an offline helper for exactly this comparison, `tools/remoteui_diff.py`, which reports the differing byte regions (and, with `--disasm`, the AArch64 around them). Contributors with access to both files should share only a redacted summary of the difference, never the binaries themselves. See [security reporting](../SECURITY.md).

See also the [display model](display-architecture.md), the [fullscreen state analysis](fullscreen-state.md) and the [USB architecture note](usb-architecture.md).
