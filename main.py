"""
OpenBiz Toolkit - Simple B2B prospecting helper
"""

def generate_prospecting_message(company_name: str, contact_name: str, value_proposition: str) -> str:
    """Generate a simple personalized B2B prospecting message."""
    message = f"""Bonjour {contact_name},

J'ai découvert {company_name} et je pense que notre solution pourrait vous intéresser.

{value_proposition}

Seriez-vous disponible pour un court échange de 15 minutes cette semaine ?

Cordialement"""
    return message


if __name__ == "__main__":
    print(generate_prospecting_message(
        company_name="Exemple SAS",
        contact_name="Madame Dupont",
        value_proposition="Nous aidons les entreprises à automatiser une partie de leur prospection B2B."
    ))
  Add first prospecting message generator
