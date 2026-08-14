# Internal Email Automation System

A Python-based automation system developed in 2024
to streamline repetitive internal email communication.

## Features

- CSV recipient management
- Email validation
- Dynamic email templates
- SMTP email delivery
- Environment-based configuration
- Logging
- Dry-run testing mode

## Technologies

- Python
- Pandas
- Jinja2
- SMTP
- python-dotenv

## Installation

Create a virtual environment:

python -m venv .venv

Activate it on Windows:

.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Create a `.env` file using `.env.example`.

## Test

Run the application without sending emails:

python -m src.main --dry-run

## Run

To send emails:

python -m src.main

## Workflow

1. Load recipient information from CSV.
2. Validate recipient data.
3. Select the appropriate email template.
4. Generate personalized email content.
5. Send email through SMTP.
6. Log the result.

## Architecture

CSV
  |
  v
Data Parser
  |
  v
Template Engine
  |
  v
Email Sender
  |
  v
SMTP Server
  |
  v
Recipient

All operations are logged for troubleshooting.