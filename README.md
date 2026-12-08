# OpenSim Currency Server — .NET 8

OpenSimulator MoneyServer source and modules, based on the original DTL/NSL Money Server by Fumi Iseki / NSL and the .NET work by Manfred Aabye.

**Stable releases:** v1.0.0 implements MySQL reconnect/recovery and currency-session recovery; v1.0.1 is an emergency security fix disabling unpaid viewer currency purchasing. These reconnect improvements are preserved in the current development branch.

**Development branch:** `feature/configurable-viewer-currency-policy` introduces **opt-in, configurable viewer currency distribution**. It is not yet a production release. The compiled DLL and the configuration below must be tested in a separate MoneyServer before use in production.

**Security:** A grid group membership check is **not proof of real-money payment**. The `group` and `all` modes below are intentionally **free currency grant** modes. Selling currency for real money must use a separate gateway that verifies payment before crediting accounts. The default `disabled` mode is safe for grids with a web checkout.

- **EN:** Configuring purchases does not disable normal balance refresh, avatar transfers, object sales, zero-price transactions or existing simulator connectivity.
- **FR :** Configurer les achats ne désactive ni l'actualisation des soldes, ni les transferts, les ventes d'objets, les transactions à zéro ou le raccordement des simulateurs existants.

## Releases and installation / Versions et installation

- [v1.0.0 — MySQL and currency session reconnection](https://github.com/Vlad-BloodMoon/opensimcurrencyserver-dotnet/releases/tag/v1.0.0)
- [v1.0.1 — Emergency viewer-purchase security fix](https://github.com/Vlad-BloodMoon/opensimcurrencyserver-dotnet/releases/tag/v1.0.1)
- [Development security and policy documentation](docs/VIEWER_CURRENCY_POLICY.md)
- [Region installation and `[Economy]` settings](docs/REGION_INSTALLATION.md)

**EN:** Preserve your own `MoneyServer.ini` and back up your currency database before updating. This example file contains **placeholder values**: do not copy it over working production configuration without adapting it. For the in-development features, configure and test a standalone test instance first.

**FR :** Conservez votre propre `MoneyServer.ini` et sauvegardez la base monétaire avant toute mise à jour. Le fichier exemple contient des **valeurs fictives** : ne remplacez pas directement la configuration de production. Testez d'abord les nouvelles fonctions sur un serveur de test.

## MoneyServer.ini — complete bilingual example / Exemple complet bilingue

This is the full content of [`bin/MoneyServer.ini.example`](bin/MoneyServer.ini.example), with English and French comments for **every** option.

Voici le contenu intégral de [`bin/MoneyServer.ini.example`](bin/MoneyServer.ini.example), commenté en **anglais et en français pour chaque option**.

```ini
; MoneyServer.ini.example — OpenSimulator MoneyServer (.NET 8)
; EN: EXAMPLE ONLY. Copy to MoneyServer.ini and adapt all values to your grid.
; FR: EXEMPLE UNIQUEMENT. Copiez vers MoneyServer.ini et adaptez les valeurs à votre grille.
; EN: Never publish passwords, real access keys, or production database credentials.
; FR: Ne publiez jamais de mots de passe, de clés réelles ni d'identifiants de production.
; EN: The viewer purchase modes below are DEVELOPMENT features, not a released version.
; FR: Les modes d'achat du viewer ci-dessous sont EN DÉVELOPPEMENT, pas encore publiés.

[Startup]
; EN: PID file path used to identify the running MoneyServer process.
; FR: Chemin du fichier PID permettant d'identifier le processus MoneyServer.
PIDFile = "/tmp/money.pid"

[MySql]
; EN: MySQL hostname or address. Use localhost if MySQL is on the same host.
; FR: Nom ou adresse du serveur MySQL. Utilisez localhost si MySQL est local.
hostname = "localhost"

; EN: MoneyServer database name (adapt to your own installation).
; FR: Nom de la base utilisée par MoneyServer (à adapter à votre installation).
database = "currency"

; EN: Database user with the necessary rights.
; FR: Utilisateur MySQL disposant des droits nécessaires.
username = "CHANGE_ME"

; EN: Database password. Use a private, strong value, never a published example.
; FR: Mot de passe MySQL. Utilisez une valeur forte et privée, jamais publiée.
password = "CHANGE_ME"

; EN: Enable MySQL connection pooling (recommended for the reconnect-enabled build).
; FR: Active le pool de connexions MySQL (recommandé pour notre version avec reconnexion).
pooling = "true"

; EN: MySQL listening port (usually 3306).
; FR: Port d'écoute de MySQL (habituellement 3306).
port = "3306"

; EN: Maximum size of the MySQL connection pool.
; FR: Nombre maximal de connexions dans le pool MySQL.
MaxConnection = "30"

; EN: Optional lifetime of pooled connections in seconds, if supported by your provider.
; FR: Durée de vie facultative des connexions du pool, en secondes, si prise en charge.
;ConnectionLifetime = "60"

[MoneyServer]
; EN: HTTP port used by MoneyServer. Ensure it matches your OpenSimulator configuration.
; FR: Port HTTP de MoneyServer. Il doit correspondre à la configuration OpenSimulator.
ServerPort = "8008"

; EN: Legacy money-purchase switch (on/off). "on" alone does NOT authorize viewer grants.
; FR: Interrupteur historique d'achat (on/off). "on" seul N'AUTORISE PAS les crédits du viewer.
CurrencyOnOff = "on"

; EN: Maximum permitted account balance, in grid currency units.
; FR: Solde maximal autorisé pour un avatar, exprimé dans la monnaie de la grille.
CurrencyMaximum = "200000"

; EN: MoneyServer's reachable URL; replace with your own host and port.
; FR: Adresse accessible de MoneyServer ; remplacez par votre hôte et votre port.
MoneyServerIPaddress = "http://money.example.invalid:8008"

; EN: Initial balance for a newly created local currency account.
; FR: Solde initial attribué lors de la création d'un compte monétaire local.
DefaultBalance = "60"

; --- VIEWER CURRENCY POLICY / POLITIQUE D'ACQUISITION DE MONNAIE DANS LE VIEWER ---
; EN: This controls only currency requests initiated from the viewer, not normal transfers.
; FR: Ces options concernent uniquement les demandes depuis le viewer, pas les transferts.
; EN: disabled = block viewer purchases (recommended for grids selling currency on a website).
; FR: disabled = bloque les achats dans le viewer (recommandé si vente sur un site web).
; EN: group = FREE grants for verified members of the configured group, with explicit opt-in.
; FR: group = crédits GRATUITS pour les membres vérifiés du groupe, sur activation explicite.
; EN: all = FREE grants for authenticated avatars, with explicit opt-in.
; FR: all = crédits GRATUITS pour les avatars authentifiés, sur activation explicite.
; EN: group/all do not verify real-money payment; never use them as a paid checkout.
; FR: group/all ne vérifient aucun paiement réel ; ne les utilisez pas pour vendre des crédits.
ViewerCurrencyPurchaseMode = "disabled"

; EN: Second, mandatory opt-in for free viewer grants; false is the safe default.
; FR: Seconde autorisation obligatoire pour les crédits gratuits ; false est le défaut sûr.
AllowUnverifiedViewerGrants = "false"

; EN: Maximum free grant in a single viewer request (when grants are explicitly enabled).
; FR: Montant maximal d'un crédit gratuit par demande (si distribution activée).
ViewerGrantMaxAmount = "100"

; EN: Maximum free grants received by one avatar per UTC day (if enabled).
; FR: Maximum de crédits gratuits par avatar et par jour UTC (si activé).
ViewerGrantDailyLimit = "1000"

; EN: Optional help/purchase URL shown in Firestorm XML-RPC error information.
; FR: Adresse d'aide/achat facultative fournie dans l'erreur XML-RPC de Firestorm.
ViewerPurchaseHelpURL = "https://example.invalid/buy-currency"

; EN: OPTIONAL separate MySQL access to the Robust group membership database.
; FR: Connexion MySQL SÉPARÉE et FACULTATIVE à la base des groupes de Robust.
; EN: Used ONLY in viewer group mode. No change to the [MySql] money connection.
; FR: Utilisée UNIQUEMENT pour le mode groupe. Aucun changement à la connexion [MySql].
; EN: false = group grants are rejected; balances and other money functions are unaffected.
; FR: false = crédits de groupe refusés ; soldes et autres fonctions monétaires inchangés.
ViewerGroupDatabaseEnabled = "false"

; EN: Hostname of MySQL storing the group membership table.
; FR: Nom de l'hôte MySQL contenant la table d'appartenance aux groupes.
ViewerGroupDatabaseHost = "localhost"

; EN: Port of this SECOND MySQL connection (usually 3306).
; FR: Port de cette DEUXIÈME connexion MySQL (habituellement 3306).
ViewerGroupDatabasePort = "3306"

; EN: Name of the database containing group membership (e.g. robust).
; FR: Nom de la base contenant les groupes (par exemple robust).
ViewerGroupDatabaseName = "robust"

; EN: Dedicated read-only MySQL user (SELECT on membership table ONLY).
; FR: Utilisateur MySQL dédié en lecture seule (SELECT sur la table des membres UNIQUEMENT).
ViewerGroupDatabaseUser = "CHANGE_ME_READ_ONLY"

; EN: Password of the dedicated read-only user; keep it private.
; FR: Mot de passe de l'utilisateur en lecture seule ; gardez-le privé.
ViewerGroupDatabasePassword = "CHANGE_ME"

; EN: Group membership table name inside ViewerGroupDatabaseName.
; FR: Nom de la table des membres dans ViewerGroupDatabaseName.
; EN: Only a table name is accepted, not "database.table".
; FR: Indiquez uniquement la table, pas "base.table".
ViewerGroupMembershipTable = "os_groups_membership"

; EN: Legacy extra group restriction. true additionally restricts even mode "all".
; FR: Restriction de groupe historique. true restreint aussi le mode "all".
CurrencyGroupOnly = "false"

; EN: UUID of the authorized group. A valid NON-ZERO UUID is REQUIRED in "group" mode.
; FR: UUID du groupe autorisé. Un UUID valide NON NUL est OBLIGATOIRE en mode "group".
; EN: Replace this placeholder with a real group UUID before enabling group grants.
; FR: Remplacez cette valeur par le véritable UUID du groupe avant l'activation.
CurrencyGroupID = "00000000-0000-0000-0000-000000000000"

; EN: Require an email address for free viewer grant eligibility when enabled.
; FR: Exige une adresse e-mail enregistrée pour recevoir des crédits gratuits, si activé.
UserMailLock = "false"

; EN: Allow zero-value transactions (important for free object purchases).
; FR: Autorise les transactions à 0 (important pour les achats d'objets gratuits).
EnableAmountZero = "true"

; EN: Legacy currency cost calculation factor; it does not prove that payment occurred.
; FR: Coefficient historique de calcul ; il ne constitue PAS une preuve de paiement.
CalculateCurrency = "10"

; EN: UUID of the banker avatar used by banker operations, not the public viewer.
; FR: UUID de l'avatar banquier, utilisé par les opérations bancaires, pas par le viewer public.
; EN: Set the actual banker UUID; a zero UUID has broader legacy behavior.
; FR: Renseignez l'UUID réel du banquier ; l'UUID nul a un comportement historique plus large.
BankerAvatar = "00000000-0000-0000-0000-000000000000"

; EN: Enable privileged forced money transfers; use only if required by your grid.
; FR: Autorise les transferts forcés privilégiés ; activez seulement si nécessaire.
EnableForceTransfer = "false"

; EN: Allow script-initiated money transfers; enable only if your scripts need it.
; FR: Autorise les transferts déclenchés par scripts ; à activer seulement si utile.
EnableScriptSendMoney = "false"

; EN: Starting balance for Hypergrid avatars (only where that feature is enabled).
; FR: Solde initial des avatars Hypergrid (si cette fonction est activée).
HGAvatarDefaultBalance = "25"

; EN: Starting balance for guest avatars (if supported and enabled).
; FR: Solde initial des avatars invités (si pris en charge et activés).
GuestAvatarDefaultBalance = "25"

; EN: Secret used by MoneyScript integration; replace with a strong PRIVATE key.
; FR: Secret utilisé par l'intégration MoneyScript ; remplacez par une clé forte et PRIVÉE.
MoneyScriptAccessKey = "CHANGE_ME"

; EN: Address used by the legacy MoneyScript integration (adapt to your architecture).
; FR: Adresse utilisée par l'intégration MoneyScript historique (à adapter).
MoneyScriptIPaddress = "127.0.0.1"

; EN: Permit Hypergrid avatars to use the currency service.
; FR: Autorise les avatars Hypergrid à utiliser le service monétaire.
EnableHGAvatar = "true"

; EN: Permit guest avatars to use the currency service.
; FR: Autorise les avatars invités à utiliser le service monétaire.
EnableGuestAvatar = "true"

; --- BALANCE NOTIFICATIONS / NOTIFICATIONS DE SOLDE ---
; EN: Messages are customizable. {0}=amount; {1}=other person's name; {2}=object.
; FR: Messages personnalisables. {0}=montant ; {1}=nom de l'autre personne ; {2}=objet.
; EN: These sample messages are in English; adapt them for your residents.
; FR: Ces textes d'exemple sont en anglais ; traduisez-les pour vos résidents.

; EN: Message to sender of an avatar gift. / FR: Message à l'expéditeur d'un don.
BalanceMessageSendGift = "Sent Gift L${0} to {1}."

; EN: Message to receiver of a gift. / FR: Message au destinataire d'un don.
BalanceMessageReceiveGift = "Received Gift L${0} from {1}."

; EN: Fee/charge notification (e.g. upload or group creation). / FR: Notification de frais.
BalanceMessagePayCharge = ""

; EN: Notification to buyer of an object. / FR: Notification à l'acheteur d'un objet.
BalanceMessageBuyObject = "Bought the Object {2} from {1} by L${0}."

; EN: Notification to seller of an object. / FR: Notification au vendeur d'un objet.
BalanceMessageSellObject = "{1} bought the Object {2} by L${0}."

; EN: Notification to purchaser of land. / FR: Notification à l'acheteur d'un terrain.
BalanceMessageLandSale = "Paid the Money L${0} for Land."

; EN: Notification to recipient of proceeds from a land sale.
; FR: Notification au bénéficiaire du produit d'une vente de terrain.
; EN: Correct setting name is RcvLandSale (NOT ScvLandSale).
; FR: Le bon nom est RcvLandSale (et NON ScvLandSale).
BalanceMessageRcvLandSale = ""

; EN: Notification of money received from an object. / FR: Monnaie reçue d'un objet.
BalanceMessageGetMoney = "Got the Money L${0} from {1}."

; EN: Legacy message when buying currency. / FR: Message historique d'achat de monnaie.
BalanceMessageBuyMoney = "Bought the Money L${0}."

; EN: Notification of a reverted transfer. / FR: Notification d'une transaction annulée.
BalanceMessageRollBack = "RollBack the Transaction: L${0} from/to {1}."

; EN: Notification when sending money. / FR: Notification lors de l'envoi d'argent.
BalanceMessageSendMoney = "Paid the Money L${0} to {1}."

; EN: Notification when receiving money. / FR: Notification lors de la réception d'argent.
BalanceMessageReceiveMoney = "Received L${0} from {1}."

[Certificate]
; EN: Legacy certificate options. Behavior depends on your HTTPS/TLS deployment.
; FR: Options de certificat historiques ; leur usage dépend de votre déploiement HTTPS/TLS.

; EN: Optional certificate-authority file.
; FR: Fichier facultatif de l'autorité de certification.
;CACertFilename = "cacert.crt"

; EN: Optional MoneyServer TLS server certificate file (PKCS#12).
; FR: Certificat TLS facultatif du serveur MoneyServer (PKCS#12).
;ServerCertFilename = "server_cert.p12"

; EN: Password for the server certificate; never publish the real value.
; FR: Mot de passe du certificat serveur ; ne publiez jamais la vraie valeur.
;ServerCertPassword = "CHANGE_ME"

; EN: Require a valid client certificate where configured (true/false).
; FR: Exige un certificat client valide si configuré (true/false).
; EN: Do not enable without reviewing all connected simulator certificates.
; FR: Ne l'activez pas sans vérifier les certificats des simulateurs raccordés.
CheckClientCert = "false"

; EN: Check the remote server certificate if the configured transport supports it.
; FR: Vérifie le certificat du serveur distant si le transport utilisé le permet.
CheckServerCert = "false"

; EN: Optional client-side certificate file (PKCS#12).
; FR: Fichier de certificat client facultatif (PKCS#12).
;ClientCertFilename = "client_cert.p12"

; EN: Password for client-side certificate; keep private.
; FR: Mot de passe du certificat client ; gardez-le privé.
;ClientCertPassword = "CHANGE_ME"
```

## Viewer policies / Politiques du viewer

| Mode | English | Français |
| --- | --- | --- |
| `disabled` | Block viewer currency creation; use a payment-verified web checkout | Bloque la création de monnaie via le viewer ; achat sécurisé sur le site |
| `group` | Explicitly enabled **free grants** to eligible group members, subject to limits | Crédits **gratuits** autorisés aux membres du groupe, soumis aux plafonds |
| `all` | Explicitly enabled **free grants** to authenticated avatars, subject to limits | Crédits **gratuits** autorisés aux avatars authentifiés, soumis aux plafonds |

**EN:** For `group`, set a real non-zero `CurrencyGroupID`, enable `AllowUnverifiedViewerGrants`, and configure a separate read-only Robust connection using `ViewerGroupDatabaseEnabled=true`, `ViewerGroupDatabaseHost`, `ViewerGroupDatabaseName`, `ViewerGroupDatabaseUser`, `ViewerGroupDatabasePassword`, and `ViewerGroupMembershipTable`. This is not a paid checkout.

**FR :** Pour `group`, renseignez un véritable `CurrencyGroupID` non nul, activez volontairement `AllowUnverifiedViewerGrants`, et configurez une connexion Robust distincte en lecture seule (`ViewerGroupDatabaseEnabled=true` et les paramètres `ViewerGroupDatabase*`). La base monétaire conserve ses identifiants actuels. Il ne s'agit pas d'une vente payante.

**EN:** Existing region modules do not need a configuration or DLL change merely to document these new server-side viewer policy options. The new feature still requires test validation before release.

**FR :** Il n'est pas nécessaire de modifier les DLL des simulateurs pour documenter ces paramètres côté serveur. Les nouvelles fonctions doivent encore être validées avant publication.
