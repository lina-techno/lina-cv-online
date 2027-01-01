# Lina Tireche — CV en ligne

**[Accéder à la version en ligne](https://lina-tireche-cv-lina-a760.vercel.app)** · [Portfolio](https://lina-tireche.tech) · [Dépôt GitHub](https://github.com/lina-techno/lina-cv-online)

![Vercel](https://img.shields.io/badge/VERCEL-PRODUCTION-111111?style=for-the-badge&labelColor=D4FF3F)

CV professionnel en français, PDF ATS et catalogue de projets.

## Fonctionnalités

- CV PDF A4 sélectionnable.
- Impression depuis le navigateur.
- Recherche instantanée parmi 26 projets.
- Filtres dépôt GitHub ou site client.
- Liens Vercel, GitHub et sites clients distincts.
- Contact, portfolio et LinkedIn.
- Génération reproductible et données centralisées.

## Stack technique

HTML5 · CSS3 · JavaScript · Python · ReportLab · Vercel

## Démarrage local

```bash
npm test
python -m http.server 8000
```

## Organisation

`generate.py` : génération avec ReportLab et python-docx (polices Liberation Sans), `projects.json` : données, `index.html` : CV web, `CV_Lina_Tireche.pdf` : CV public, `app.js` : filtres.

## Déploiement

Production Vercel dans l’équipe lina. Aucun secret nécessaire. Les fichiers générés et les secrets locaux sont exclus du dépôt.

## Limites et confidentialité

Seul le PDF est publié. Le fichier Word est privé et exclu du dépôt et du déploiement. Aucun résultat ATS garanti ni expérience non confirmée.

---
[Lina Tireche](https://lina-tireche.tech) · [GitHub](https://github.com/lina-techno)

Les nouvelles références incluent LinaTraduit, Car Brands API et le site client AboniDZ (sans démonstration Vercel).
