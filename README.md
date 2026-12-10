# EPICS

### Description générale
Epics est un logiciel à destination des particuliers et des PME pour gérer des calendriers numériques. Il est possible de créer des calendriers, de modifier des calendriers déjà existants et de exporter pour être partagés. Ces calendriers pourront ensuite être importés vos calendriers sur vos différents appareils. Epics ne prétend pas remplacer des outils tels qu'Outlook ou les calendriers sur Android ou IOS, mais c'est un logiciel qui propose deux intérêts:
- gratuit, local et open-source: permet d'assurer une souveraineté sur ses données
- haute personnalisation: l'utilisateur peut personnaliser le logiciel afin qu'il réponde à ses besoins techniques mais aussi modifier l'apparence, et tout ça à partir du fichier de configuration

Il dispose d'une interface graphique pour une utilisation classique mais peut aussi être utilisé comme un module Python pour une intégration dans des automatisations. La documentation complète de l'interface graphique est disponible sur le PDF et celle du module sur une page Web qui seront disponible une fois la version 1.0 sortie.

### Utilisation technique
Epics permet de créer des fichier Icalendars en suivant la norme [RFC 5545](https://datatracker.ietf.org/doc/html/rfc5545). Comme dit précédemment, epics peut être utilisé dans un workflow Python en tant que module, après avoir exécuté la commande `pip install -r requirements.txt`.

Ce projet est un projet personnel qui ne cherche pas à rivaliser avec les géants de tech ni se placer comme remplacement d'outils déjà existants mais comme un outil en plus qui se démarque par sa haute personnalisation et modularité, comme une sur-couche notamment du module Python [py-icalendar](https://icalendar.org/) déjà existant.

### TODO
Voici la liste des fonctionnalités ou correctifs qui sont prévus pour les futures versions:
- core:
    * descriptive:
        - [ ] attachment
        - [x] categories
        - [x] classification
        - [x] comment
        - [x] description
        - [x] geographic position
        - [x] location
        - [x] percent-complete
        - [x] priority
        - [ ] resources
        - [x] status
        - [x] summary
    * datetime:
        - [ ] completed
        - [x] dtend
        - [x] dtstart
        - [x] duration
        - [x] freebusy time
        - [x] transparency
    * timezone:
        - [ ] identifier
        - [ ] name
        - [ ] offset from
        - [ ] offset to
        - [ ] tzid url
    * relation:
        - [ ] attendee
        - [ ] contact
        - [ ] organizer
        - [ ] recurid
        - [ ] related to
        - [ ] url
    * recurrence:
        - [ ] exception
        - [ ] recurrence dt
        - [ ] rrule
- fonctionnalités:
    * [ ] mettre en place la personnalisation des textes
    * [ ] mettre en place les différentes langues possibles
    * [ ] permettre à l'utilisateur de vérifier la validité d'un fichier ics
    * [ ] gérer les fuseaux horaires
    * [ ] ajouter les alarmes
    * [ ] ajouter les journaux
    * [ ] ajouter les tâches
- correctifs:
    * [ ] améliorer l'interface utilisateur
    * [ ] comprendre pq `Resources.__str__()` ne fonctionne pas
- autres:
    * [ ] générer la documentation utilisateur graphique
    * [ ] générer la documentation utilisateur Python