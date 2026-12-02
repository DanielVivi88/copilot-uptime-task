
# System Uptime Script Using GitHub Copilot

## Project Overview

The objective of this project was to use GitHub Copilot to generate a Python script that displays system uptime and improve its security and reliability.

## GitHub Copilot Experience

I used the following prompt:

"Create a script to print system uptime in copilot_test.py file"

Copilot generated a Python script that reads system uptime from `/proc/uptime`, uses `time.monotonic()` as a fallback, and displays uptime in a human-readable format.

## Code Improvements

I modified the generated script to improve its security and reliability:

- Replaced `time.monotonic()` with `subprocess.run()` as a fallback.
- Added validation for invalid uptime values.
- Added a five-second timeout.
- Used command execution without a shell.
- Improved exception handling.
- Added explicit error messages and exit codes.
- Added a dedicated `main()` function.

## Requirements

- Linux operating system
- Python 3.7 or later
- No additional Python packages required

## How to Run the Script

Execute the following command:

```bash
python3 copilot_test.py
```

## Testing and Results

I tested the improved script using GitHub Codespaces in a Linux environment.

| Command | Actual result | Status |
|---|---|---|
| python3 copilot_test.py | System uptime: 00:17:50 | PASS |
| echo $? | 0 | PASS |
| uptime -p | up 18 minutes | PASS |
| cat /proc/uptime | 1120.51 1584.23 | PASS |

The script executed successfully and returned exit code 0.

The results were consistent with the native Linux uptime command. Minor differences were expected because the commands were executed at different times.

The normal execution path was tested successfully. The fallback mechanism and error scenarios were not tested separately.

## Conclusion

GitHub Copilot helped accelerate the development process by generating the initial Python script.

Reviewing and improving the generated code increased its reliability, security, and maintainability.

This exercise demonstrated the importance of combining AI-assisted code generation with human review and practical testing.
