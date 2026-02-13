from langchain.llms import Ollama

# --- Données d'entrée (extrait simplifié) ---
data = {
    "CA_total": "85,3M€",
    "clients_actifs": 291,
    "factures_emises": 48936,
    "busines_units": ["MI", "MO", "TP"],
    "MI": {"CA": "59,4M€", "clients": 22, "croissance": "+28.9%"},
    "MO": {"CA": "14,8M€", "clients": 142, "croissance": "-41.9%"},
    "TP": {"CA": "11,0M€", "clients": 129, "croissance": "+21.6%"},
    "clients_mineurs": [
        {"nom": "IAMGOLD ESSAKANE SA", "CA": "34,1M€"},
        {"nom": "SEMAFO BURKINA FASO SA", "CA": "24,1M€"}
    ]
}

# --- Construction du prompt directement ---
prompt = f"""
Voici les données clés de Neemba Burkina 2025 :

- CA total : {data['CA_total']}
- Clients actifs : {data['clients_actifs']}
- Factures émises : {data['factures_emises']}
- Business Units : {', '.join(data['busines_units'])}

Détail par Business Unit :
MI : CA {data['MI']['CA']}, Clients {data['MI']['clients']}, Croissance {data['MI']['croissance']}
MO : CA {data['MO']['CA']}, Clients {data['MO']['clients']}, Croissance {data['MO']['croissance']}
TP : CA {data['TP']['CA']}, Clients {data['TP']['clients']}, Croissance {data['TP']['croissance']}

Clients majeurs :
1. {data['clients_mineurs'][0]['nom']} : {data['clients_mineurs'][0]['CA']}
2. {data['clients_mineurs'][1]['nom']} : {data['clients_mineurs'][1]['CA']}

Rédige une synthèse claire et concise de l'activité, en insistant sur les points importants et la dynamique business.
"""

# --- Initialisation du LLM Ollama ---
llm = Ollama(model="llama2", temperature=0.3)

# --- Génération du texte ---
result = llm(prompt)

# --- Affichage du résultat ---
print(result)

