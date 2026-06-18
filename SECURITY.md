# Contributing

Contributions are welcome! Please open an issue or pull request.

## Setup

1. Clone the repo
2. Create a virtual environment
3. Install dependencies: pip install -r requirements.txt
4. Copy .env.example to .env and fill in your Azure credentials

## Code Style

- Run uff check . before committing
- Add type hints to all functions
- Include docstrings for public APIs

## Testing

Run tests with: pytest
"@ | Set-Content -Path "C:\Users\shoai\AppData\Local\Temp\opencode\cv-chatbot\CONTRIBUTING.md"
& "C:\Program Files\Git\bin\git.exe" -C C:\Users\shoai\AppData\Local\Temp\opencode\cv-chatbot add CONTRIBUTING.md
& "C:\Program Files\Git\bin\git.exe" -C C:\Users\shoai\AppData\Local\Temp\opencode\cv-chatbot commit -m "Add contributing guide" 2>&1 | Out-String

@"
# Security Policy

## Reporting a Vulnerability

If you discover a security issue, please do not open a public issue.
Send details to the repository owner directly via GitHub.

## Best Practices

- Never commit .env or real credentials
- Use Azure Key Vault for production secrets
- Keep dependencies updated
