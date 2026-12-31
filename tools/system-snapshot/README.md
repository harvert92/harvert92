# System Snapshot

A small Python command-line utility for collecting basic system inventory. This is a standalone learning project separate from CoreStride.

## What it reports

- Operating system, CPU architecture and logical CPU count
- Python version
- Total and available capacity of the volume containing the user's home directory

A simple learning threshold marks less than 10% free disk space for inspection. This does not diagnose a failed drive or establish the cause of slow performance.

## Run

Requires Python 3.10 or newer. No third-party packages or administrator rights are needed.

```sh
python snapshot.py
python snapshot.py --json
python -m unittest -v
```

## Example

The output is based on the computer running the script. A JSON result can be useful for additional processing or comparison between reports.

## Design

The tool reads system and disk information and prints the result locally. It does not collect the username, device serial number, network address, credentials, or file contents, and sends no network requests. It does not modify system settings.

The unit tests cover disk calculations, the notice boundary and invalid inputs. The utility was smoke-tested on Linux. Native Windows execution still needs verification before it can be described as Windows-tested.

## Next experiments

Try writing a separate parser for the JSON output or adding unit tests for unavailable system information.
