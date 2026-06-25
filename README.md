# URL Redirection Automation System

A comprehensive automation tool designed to navigate complex redirection flows (such as `vplink.in` and intermediate landing pages) using residential proxies. This system replicates human-like interactions, including scan simulations, countdown waits, and multi-page navigation.

## Features

- **Residential Proxy Integration**: Seamlessly connects through high-quality residential proxies.
- **Human-like Interaction**: Simulates scrolling, clicking, and waiting to bypass bot detection.
- **Generalized Flow**: Works with any starting URL following the supported redirection patterns.
- **Playwright Powered**: Uses the robust Playwright library for reliable browser automation.
- **Verified Destination**: Automatically captures and verifies the final destination link.

## Prerequisites

- Python 3.8+
- Playwright
- A valid residential proxy (pre-configured in the script)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/[username]/url-redirection-automation.git
   cd url-redirection-automation
   ```

2. Install the required Python packages:
   ```bash
   pip install playwright
   playwright install chromium
   ```

## Usage

Run the main automation script:

```bash
python3 final_generalized_automation.py
```

When prompted, enter the starting URL you wish to automate.

## Project Structure

- `final_generalized_automation.py`: The core automation script.
- `vplink_specialized_automation.py`: A specialized script optimized specifically for the VPLINK redirection flow.
- `navigation_report.md`: Detailed documentation of the navigation flow logic.
- `interaction_flow.md`: Technical breakdown of the step-by-step actions.

## License

This project is for educational and automation research purposes.
