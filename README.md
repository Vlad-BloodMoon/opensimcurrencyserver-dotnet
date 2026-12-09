# OpenSim Currency Server — .NET 8

OpenSimulator MoneyServer and region modules. Based on the original DTL/NSL Money Server by Fumi Iseki / NSL and the .NET work by Manfred Aabye.

EN: This build supports normal currency operations (balances, avatar transfers, object purchases including zero-price objects, Hypergrid where enabled) and automatic MySQL reconnection. Firestorm currency acquisition can be disabled, granted FREE to all eligible authenticated avatars, or granted FREE only to an authorized OpenSim group.

FR : Cette version conserve les opérations monétaires classiques (soldes, transferts, achats d'objets y compris gratuits, Hypergrid si activé) et la reconnexion automatique à MySQL. Les demandes de monnaie via Firestorm peuvent être refusées, autorisées GRATUITEMENT à tous les avatars authentifiés éligibles, ou réservées GRATUITEMENT à un groupe OpenSim.

**IMPORTANT / IMPORTANT :** Viewer `group` and `all` modes distribute currency **without verifying a real-money payment**. Never enable them to sell currency. / Les modes `group` et `all` distribuent de la monnaie **sans vérifier un paiement réel**. Ne les utilisez jamais pour vendre de la monnaie.

## Installation / Installation

1. **EN:** Back up MoneyServer.dll, MoneyServer.ini and the currency database; stop MoneyServer before replacing the DLL. **FR :** Sauvegardez MoneyServer.dll, MoneyServer.ini et la base monétaire ; arrêtez MoneyServer avant de remplacer la DLL.
2. **EN:** Use your existing, compatible .NET 8 OpenSimulator MoneyServer installation. Replace **MoneyServer.dll** with the corresponding release build. Do not copy the example INI on top of a working file. **FR :** Utilisez votre installation MoneyServer OpenSimulator .NET 8 compatible ; remplacez **MoneyServer.dll** par celle de la release. N'écrasez jamais votre INI fonctionnel avec l'exemple.
3. **EN:** For a new installation copy [bin/MoneyServer.ini.example](bin/MoneyServer.ini.example) to MoneyServer.ini, fill in database credentials, port, MoneyServerIPaddress and security settings. **FR :** Pour une installation neuve, copiez le fichier exemple et renseignez les accès MySQL, le port, MoneyServerIPaddress et les paramètres de sécurité.
4. **EN:** Select a viewer policy using the recipes below. Restart MoneyServer and test balance, transfer, 0-cost sale, and the Firestorm purchase/refusal flow. **FR :** Choisissez un mode ci-dessous, redémarrez MoneyServer puis testez solde, transfert, achat à 0 et parcours d'achat/refus Firestorm.

See [region installation](docs/REGION_INSTALLATION.md) for simulator setup. Existing compatible region DLLs usually do **not** require replacement when updating only the MoneyServer-side viewer policy. / Voir [l'installation des régions](docs/REGION_INSTALLATION.md). Les modules de région compatibles déjà installés ne nécessitent généralement pas de remplacement pour la seule politique d'acquisition côté MoneyServer.

## Choose a viewer currency policy / Choisir le mode de distribution

| Mode | English | Français |
| --- | --- | --- |
| `disabled` | No free currency acquisition from viewer; normal currency transfers and sales still work. | Pas de distribution gratuite via viewer ; transferts et ventes fonctionnent toujours. |
| `all` | Any eligible authenticated avatar can request FREE in-world currency within limits. Useful for roleplay grids. | Tout avatar authentifié éligible peut recevoir GRATUITEMENT de la monnaie dans la limite des plafonds. Adapté aux grilles roleplay. |
| `group` | Only authenticated avatars in one designated OpenSim group can receive FREE currency. | Seuls les avatars authentifiés membres d'un groupe OpenSim défini reçoivent GRATUITEMENT la monnaie. |

**EN:** `CurrencyOnOff = "on"` is still read by the server and **must remain on** for `all` or `group` grants. It does NOT allow grants on its own: `ViewerCurrencyPurchaseMode` and `AllowUnverifiedViewerGrants` must also allow them.

**FR :** `CurrencyOnOff = "on"` reste utilisé par le code et doit être **sur on** pour les distributions `all` ou `group`. À lui seul, il n'autorise aucun crédit : `ViewerCurrencyPurchaseMode` et `AllowUnverifiedViewerGrants` sont aussi requis.

### A — External checkout or no free credits / Achat externe ou aucun crédit gratuit

```ini
CurrencyOnOff = "on"
ViewerCurrencyPurchaseMode = "disabled"
AllowUnverifiedViewerGrants = "false"
ViewerPurchaseHelpURL = "https://example.invalid/currency-help"
```

**EN:** Use this for grids that sell currency on a verified payment website, or grids that do not distribute viewer currency at all. The URL can lead to your own shop, instructions or any webpage. **FR :** Pour une grille qui vend sa monnaie sur un site contrôlant le paiement, ou qui ne souhaite aucune distribution. L'URL peut mener vers une boutique, une page d'aide ou n'importe quelle page web.

### B — Free roleplay currency for everyone / Monnaie roleplay gratuite pour tous

```ini
CurrencyOnOff = "on"
ViewerCurrencyPurchaseMode = "all"
AllowUnverifiedViewerGrants = "true"
ViewerGrantMaxAmount = "200"
ViewerGrantDailyLimit = "1000"
```

**EN:** No Robust group database connection is required. Each approved grant creates currency; amounts are limited per request and per avatar per UTC day. **FR :** Aucune connexion à la base des groupes Robust n'est nécessaire. Chaque distribution crée de la monnaie ; les plafonds s'appliquent par demande et par avatar, par jour UTC.

### C — Free roleplay currency for one group / Monnaie roleplay gratuite pour un groupe

```ini
CurrencyOnOff = "on"
ViewerCurrencyPurchaseMode = "group"
AllowUnverifiedViewerGrants = "true"
ViewerGrantMaxAmount = "200"
ViewerGrantDailyLimit = "1000"
CurrencyGroupID = "REPLACE_WITH_REAL_GROUP_UUID"
ViewerGroupDatabaseEnabled = "true"
ViewerGroupDatabaseHost = "localhost"
ViewerGroupDatabasePort = "3306"
ViewerGroupDatabaseName = "robust"
ViewerGroupDatabaseUser = "CHANGE_ME_READ_ONLY"
ViewerGroupDatabasePassword = "CHANGE_ME"
ViewerGroupMembershipTable = "os_groups_membership"
```

**EN:** Replace the group UUID with a real, non-zero UUID. Create a dedicated MySQL account with SELECT-only access to the membership table; it is **separate** from the `[MySql]` money database. A missing/failed group lookup denies the grant. **FR :** Remplacez l'UUID par celui d'un groupe existant, non nul. Créez un utilisateur MySQL dédié avec le seul droit SELECT sur la table des membres. Cette connexion est **distincte** de la base monétaire `[MySql]`. Une erreur de lecture du groupe refuse le crédit.

**EN:** Do not set the legacy `CurrencyGroupOnly` to true for mode `all`: it adds a group restriction. You do not need to specify it in a new INI; its default is false. **FR :** Ne positionnez pas l'ancien `CurrencyGroupOnly` sur true avec le mode `all` : il ajoute une restriction de groupe. Inutile de le renseigner dans un nouveau INI (valeur par défaut false). If upgrading, review your existing value. / En cas de mise à jour, vérifiez sa valeur actuelle.

## Redirect after denial / Redirection après refus

`ViewerPurchaseHelpURL` is **optional**, and it may point to **any URL**: purchase terminal, roleplay currency instructions, FAQ, donation page, or grid website. It does not have to be a payment module. When a viewer request includes a valid avatar UUID, MoneyServer appends `?uuid=<avatar UUID>` (or `&uuid=` if the URL already contains a query). The literal `{uuid}` placeholder is also supported for a custom URL format.

`ViewerPurchaseHelpURL` est **facultatif**, et accepte **n'importe quelle adresse** : terminal d'achat, explications roleplay, FAQ, dons, site de grille. Aucun module monétaire web n'est obligatoire. Si le viewer envoie un UUID d'avatar valide, MoneyServer ajoute `?uuid=<UUID avatar>` (ou `&uuid=` en présence d'autres paramètres). La variable `{uuid}` permet également de personnaliser l'URL.

```ini
ViewerPurchaseHelpURL = "https://example.invalid/grid/currency"
; Example result / Résultat exemple :
; https://example.invalid/grid/currency?uuid=aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee
```

**SECURITY / SÉCURITÉ :** The URL parameter is a convenience, **not an identity check or payment proof**. Web terminals must authenticate the user and verify payments server-side before credits. / Le paramètre URL facilite la navigation, mais **ne prouve ni l'identité ni un paiement**. Les sites doivent authentifier leurs utilisateurs et vérifier les paiements côté serveur.

## Free grant confirmation / Confirmation des crédits gratuits

**EN:** The short notification sent via region `UpdateBalance` after a successful free viewer grant is configurable. This does **not** replace Firestorm's separate, built-in payment confirmation dialog. Any URL shown in the notification may appear as plain text, depending on the viewer.

**FR :** La petite notification envoyée par `UpdateBalance` après un crédit gratuit réussi est personnalisable. Cela ne remplace **pas** la grande fenêtre de confirmation de paiement intégrée à Firestorm. Selon le viewer, l'URL de l'historique peut s'afficher en texte brut et ne pas être cliquable.

```ini
ViewerGrantSuccessMessage = "Vous avez reçu {amount} BM$. Vos transactions : {url}"
ViewerGrantHistoryURL = "https://example.invalid/transactions/transactions_user.php"
```

**EN:** `{amount}` inserts the granted amount, `{uuid}` the avatar UUID, and `{url}` the configured history URL with `?uuid=` automatically appended (or `&uuid=`). The history URL can also contain `{uuid}` explicitly. Set the history URL to an empty string if no site exists. Do not treat the URL UUID as authentication.

**FR :** `{amount}` représente le montant reçu, `{uuid}` l'UUID de l'avatar, et `{url}` le lien historique complété automatiquement par `?uuid=` (ou `&uuid=`). L'adresse peut également contenir directement `{uuid}`. Laissez l'adresse vide si vous ne disposez pas de page d'historique. Le paramètre UUID ne remplace pas une authentification.

## Configuration reference / Référence de configuration

See the [complete bilingual annotated INI example](bin/MoneyServer.ini.example). It contains parameters needed for the money database, network, grants, group access, Hypergrid, script transfers and notifications, without obsolete duplicate purchase switches in the beginner-facing settings.

Voir le [fichier INI commenté en français et anglais](bin/MoneyServer.ini.example). Il couvre base monétaire, réseau, distributions, groupes, Hypergrid, transferts par scripts et notifications, sans multiplier les anciens réglages redondants.

Additional legacy options such as `CalculateCurrency` are intentionally omitted from the beginner-facing example when not used by the viewer grant flow. Do not remove settings from an existing production INI without checking integrations. / Certains anciens paramètres comme `CalculateCurrency` sont volontairement absents de l'exemple simplifié lorsqu'ils ne servent pas à la distribution via viewer. Ne supprimez pas de réglages d'une configuration de production sans contrôler les intégrations.

## Validation / Vérification

**EN:** Before going live, check authenticated group membership or open access according to your selected mode; denied avatars must receive no credits, permitted avatars must be limited, and balances/transfer/object sales must continue to work. Back up the money database, not just the DLL. **FR :** Avant mise en service, vérifiez les membres du groupe ou l'accès général selon le mode choisi ; les avatars refusés ne doivent recevoir aucun crédit, les crédits autorisés sont plafonnés, et soldes/transferts/ventes doivent rester opérationnels. Sauvegardez la base monétaire, pas seulement la DLL.

For technical security details / Détails de sécurité : [Viewer currency policy](docs/VIEWER_CURRENCY_POLICY.md).
