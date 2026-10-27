# CS50 final projects

Final projects I built for three of Harvard's CS50 courses (2022–2023), when I started programming alongside my work as a mechanical engineer. Each folder has the project's original README and a link to its video demo.

| Course | Project | Stack | Certificate |
| --- | --- | --- | --- |
| CS50x — Introduction to Computer Science (2022) | [CarStore Marketplace](cs50x-carstore/) — car listings with search by brand and model, accounts and seller contact | Python, Flask, SQLite, HTML, CSS | [Verify](https://cs50.harvard.edu/certificates/36fc8e19-10b9-4a82-bcf6-599bc2db30f1) |
| CS50P — Introduction to Programming with Python (2023) | [Motorcycle Service List](cs50p-motorcycle-service-list/) — command-line tool that lists the maintenance due at a given mileage and exports it as a PDF | Python, pytest, FPDF, Sphinx | [Verify](https://cs50.harvard.edu/certificates/7996a4e4-1c70-4126-8fb2-9dfe4ff057a8) |
| CS50W — Web Programming with Python and JavaScript (2023) | [AI Chat](cs50w-ai-chat/) — Django chatbot on the OpenAI API with selectable and custom personalities, accounts and chat history | Python, Django, JavaScript, OpenAI API | [Verify](https://cs50.harvard.edu/certificates/f9f2c799-8aea-428d-9b47-cce10de202af) |

## What changed from the submitted versions

The code is kept as I submitted it, so it shows where I started. The only changes are for privacy and security:

- **CarStore:** `carstore.db` keeps its schema and the brand/model reference tables; the user accounts and car listings were removed.
- **AI Chat:** the Django secret key and the e-mail credentials are read from environment variables (`DJANGO_SECRET_KEY`, `EMAIL_FROM`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`). The OpenAI key already was (`OPENAI_KEY`).
- Compiled Python caches were left out.

## Notes

- `cs50x-carstore/helpers.py` is adapted from the distribution code of CS50's *Finance* problem set.
- The CarStore upload paths in `app.py` point to the CS50 Codespace where it was developed.
- The Motorcycle Service List reads the manufacturer's service schedule from `superbike_maintenance.csv`, which was not part of the submission.
- `cs50w-ai-chat/requirements.txt` is a full freeze of my CS50 environment at the time, so it lists more packages than the project uses.
- Problem-set solutions are not published, in line with CS50's academic honesty policy.
