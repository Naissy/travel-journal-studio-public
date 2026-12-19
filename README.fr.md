# Travel Journal Studio · Créer un carnet de voyage interactif avec l’IA

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Español](README.es.md)

**Travel Journal Studio** est une extension open source pour Codex et les assistants IA compatibles avec les compétences locales (« skills »). À partir de quelques idées, d’un itinéraire ou d’un PDF, l’assistant crée un carnet de voyage illustré sous forme de site web pour ordinateur et mobile.

À la maison, feuilletez votre itinéraire en double page. Dans le train, touchez la carte du jour pour retrouver la prochaine étape et les bonnes adresses du quartier.

[Installer la compétence dans Codex](#install) · [Tester la démo en local avec Python 3](#demo) · [FAQ](#faq)

## Huit jours dans le Kansai au Japon

![Double page de Kyoto avec parcours illustré et onglets par jour](docs/screenshots/kansai-desktop.webp)

La démo en chinois présente un voyage fictif du 3 au 10 janvier 2030. Sélectionnez une date pour consulter le programme, les idées de repas et le nombre de pas estimé. Touchez un lieu pour ouvrir sa fiche ou passez au plan de ville.

<img src="docs/screenshots/kansai-mobile.webp" width="320" alt="Vue mobile d’Osaka avec carte interactive et choix du jour" />

<a id="install"></a>
## Installer la compétence dans Codex

Pour une première installation, lancez cette commande avec Git puis relancez votre application. Si le dossier existe déjà, vérifiez vos modifications locales avant la mise à jour.

```bash
git clone https://github.com/Naissy/travel-journal-studio-public.git ~/.codex/skills/travel-journal-studio
```

### Exemple de demande à partir d’un PDF

> $travel-journal-studio Prépare un carnet de voyage pour deux amis à Kyoto et Osaka du 5 au 9 avril 2027. On aime les jardins et les petits cafés. Garde les réservations du PDF joint et signale les conflits horaires. Commence par une journée avec une carte illustrée et des fiches de lieux cliquables, lisibles sur mobile.

<a id="demo"></a>
## Tester la démo en local avec Python 3

Ces commandes reconstruisent l’exemple depuis la racine du dépôt cloné. Pour créer votre propre itinéraire, appelez la compétence dans une conversation.

```bash
cd ~/.codex/skills/travel-journal-studio
python3 example/studio/build.py
python3 -m http.server 8000 --directory example/site
```

[http://localhost:8000](http://localhost:8000) · Ouvrez l’aperçu local. Le fond de carte et les taux de change récents nécessitent une connexion. Le guide de poche contient des exemples.

## Que peut-on personnaliser ?

- **Rythme et itinéraire** — Demandez un simple itinéraire ou un site complet. Par défaut, la journée commence à 9 h et se termine à l’hôtel à 20 h, heure locale, dîner et trajet retour compris. Si une réservation change, demandez la mise à jour du programme, des repères et des fiches.
- **[Compagnons en pixel art](references/traveler-profiles.md)** — Choisissez un personnage original, un avatar à votre image ou aucun personnage. La photo est facultative. Un questionnaire optionnel de huit questions permet de visualiser vos préférences de voyage.
- **[Guide de poche](references/destination-pocket.md)** — Demandez des conseils sur les transports, les paiements, les usages locaux et les expressions utiles, avec sources et dates de vérification. Pour un circuit dans plusieurs pays, les informations et les devises sont à vérifier pour chaque étape.

## FAQ

### La carte peut-elle me guider en temps réel ?

La démo utilise Leaflet et OpenStreetMap. Les pointillés indiquent l’ordre des visites. Pour le guidage GPS ou les correspondances, utilisez une application de navigation.

![Carte des hôtels et des sites à visiter](docs/screenshots/gps-map.webp)

### Puis-je préparer un voyage hors du Japon ?

Oui. Précisez les sources locales et les devises souhaitées. Le convertisseur yen japonais / yuan chinois de la démo affiche un taux indicatif daté.

<img src="docs/screenshots/pocket-guide.webp" width="650" alt="Guide avec recherche et convertisseur de devises" />

### Les réservations et la publication sont-elles automatiques ?

Les réservations restent à votre charge. L’assistant prépare les fichiers modifiables et vérifie les pages. La publication requiert votre accord. Retirez les données privées avant tout partage public.

## Documentation technique et licence

[SKILL.md](SKILL.md) · [Workflow](references/workflow.md) · [Data contract](references/data-contract.md) · [Performance](references/loading-performance.md) · [Maintenance](references/maintenance.md) · [Contributing](CONTRIBUTING.md)

Le code et la documentation d’origine sont sous licence [MIT](LICENSE). Les illustrations et les personnages fictifs de la démo sont des images générées. Consultez les mentions relatives aux tiers pour les polices et les cartes. [THIRD_PARTY.md](THIRD_PARTY.md)
