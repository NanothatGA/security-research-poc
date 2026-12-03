# [VULN-ID] Titre court de la vulnérabilité

- **Cible :** `exemple.com` / Endpoint API
- **Sévérité estimée :** P4 / P3 (Score CVSS v3.1 : X.X)
- **Statut :** En cours de triage / Corrigé

## 1. Résumé technique
Description concise de la faille identifiée et du composant affecté.

## 2. Étapes de reproduction (Proof of Concept)
1. Envoyer la requête suivante vers l'endpoint cible :
   ```http
   GET /api/v1/resource?param=PAYLOAD HTTP/1.1
   Host: cible.exemple.com
