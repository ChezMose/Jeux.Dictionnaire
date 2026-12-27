# Jeux.Dictionnaire

Une liste de plus de 5000 mots français, qualifiés pour être tirés au hasard dans des jeux : faire deviner un mot avec des indices (type Taboo, Time's Up, Codenames), chercher des mots proches, mimer, dessiner…

Le fichier principal est **[`mots.md`](mots.md)** : un seul tableau Markdown, une ligne par mot, trié par ordre alphabétique. Le format est pensé pour être lu par un humain comme par un LLM, qui peut piocher dedans ou filtrer selon les colonnes.

## Contenu

- **Noms communs, adjectifs et verbes** uniquement.
- Les noms sont au singulier (sauf les mots qui n'existent qu'au pluriel, comme « lunettes » ou « vacances »), les adjectifs au masculin singulier et les verbes à l'infinitif.
- Les **mots composés et expressions nominales** sont acceptés : « arc-en-ciel », « salle de bain », « pomme de terre »…
- **Exclus** : les noms propres (y compris les fêtes comme Noël ou Pâques), les sigles (TGV, ADN…), les mots étrangers peu courants et les mots trop pointus ou ésotériques.
- Les mots **familiers, vulgaires et les insultes sont inclus**. La colonne *Âge min* les classe en « 14+ », ce qui permet aux jeux pour enfants de les écarter.

## Colonnes

| Colonne | Valeurs | Signification |
|---|---|---|
| **Mot** | texte | Le mot, avec ses accents. |
| **Type** | `nom`, `adjectif`, `verbe`, `homographe` | Nature grammaticale. `homographe` désigne un mot qui s'écrit pareil mais appartient à deux natures avec des sens différents (ex. *boucher* : le métier / l'action de boucher ; *bleu* : la couleur / l'ecchymose ; *devoir*, *goûter*, *rire*…). Un jeu peut ainsi les inclure ou les éviter. |
| **Âge min** | `4`, `6`, `8`, `10`, `12`, `14+` | Âge à partir duquel le mot est considéré comme compris par un joueur. Ce sont des paliers (≈ maternelle, CP, CE2, CM2, 5e, adolescent/adulte). Le palier `14+` sert aussi à mettre de côté les mots grossiers ou les sujets réservés aux adultes. |
| **Catégorie** | 30 thèmes | Un seul thème par mot : Animaux, Nourriture et boissons, Maison et objets, Vêtements et accessoires, Corps et santé, Famille et relations, Métiers, École et savoir, Nature et paysages, Météo et saisons, Transports, Ville et lieux, Émotions et sentiments, Caractère et qualités, Couleurs et formes, Sports et loisirs, Arts et culture, Technologie et sciences, Temps et mesures, Argent et commerce, Justice et droit, Société et politique, Religion et croyances, Imaginaire et merveilleux, Guerre et conflits, Communication et langage, Actions et mouvements, Pensée et esprit, Description générale, Familier et grossier. |
| **Concret** | `oui`, `non` | `oui` pour ce qui se voit, se touche, se dessine ou se mime facilement (*chaise*, *nager*, *rouge*) ; `non` pour les notions abstraites (*justice*, *jalousie*, *réfléchir*). |
| **Fréquence** | `très courant`, `courant`, `moins courant`, `rare` | Fréquence d'usage approximative dans la langue de tous les jours. |
| **Curation** | étiquettes, vide si rien à signaler | Voir ci-dessous. |
| **Homophones** | `oui`, `non` | `oui` si le mot se prononce comme un autre mot français écrit différemment : *chant* / *champ*, *vers* / *verre* / *vert*, *mère* / *mer* / *maire*. L'autre mot peut être une forme conjuguée ou accordée (*pain* / *peint*, *nez* / *né*). Utile pour éviter les mots ambigus quand le mot est lu à voix haute. Les mots qui ont plusieurs sens pour une même orthographe (*avocat*) ne sont pas des homophones : ils sont signalés par `plusieurs sens` dans la colonne Curation. |

### Étiquettes de la colonne *Curation*

| Étiquette | Signification |
|---|---|
| `plusieurs sens` | Mot à double sens (*avocat*, *souris*, *mousse*, *carte*…). C'est souvent un atout pour les jeux d'indices. |
| `familier`, `argot`, `vulgaire`, `insulte`, `juron`, `péjoratif` | Niveau de langue. |
| `dont sexuel` | L'un des sens du mot est sexuel (*coucher*, *sauter*). |
| `sensible` | Sujet délicat (violence, drogue, discriminations, maladie grave…). À exclure selon le public. |
| `à vérifier (type)` | Le mot s'emploie couramment comme nom **et** comme adjectif dans un sens proche (*malade*, *riche*, *pauvre*…). Une seule nature a été retenue, à confirmer. |

## Mots bannis

L'app [Générateur de mot](https://github.com/ChezMose/Jeux.GenerateurDeMot) permet de bannir un mot, puis d'envoyer la liste ici. L'envoi ouvre une issue « Mots bannis », et un [workflow](.github/workflows/mots-bannis.yml) crée une PR qui supprime ces mots de `mots.md`. Rien n'est supprimé tant que la PR n'est pas fusionnée.

## Exemples d'utilisation avec un LLM

> « Pioche 10 mots dans `mots.md` avec un âge min de 8 ou moins, concrets, sans étiquette dans la colonne Curation. »

> « Donne-moi 5 mots de la catégorie Justice et droit, type nom, fréquence courant ou très courant. »

> « Tire 10 mots sans homophones, pour les lire à voix haute. »

## Méthode et limites

La liste a été constituée et qualifiée à la main, à l'aide d'un assistant IA, à partir de connaissances générales sur le vocabulaire français et son acquisition. **Les âges, les fréquences et les homophones sont des estimations raisonnées, pas des mesures** issues d'un corpus ou d'une étude. Ils donnent un ordre de grandeur fiable pour trier les mots, mais certaines valeurs méritent sûrement d'être ajustées à l'usage.

Les contributions et corrections sont les bienvenues.
