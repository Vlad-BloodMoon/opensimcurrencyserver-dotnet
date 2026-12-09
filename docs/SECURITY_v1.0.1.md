# MoneyServer v1.0.1 — security fix for unpaid viewer currency purchases

**Security advisory — 7 December 2026.**

The v1.0.0 money server can accept the viewer's built-in "Buy Currency" flow via `/currency.php` without independently verifying a real-world payment. The issue can mint currency without payment. Grid operators should update their **MoneyServer host**, not just the region modules.

## Update urgently
1. Back up the currency database and the current `MoneyServer.dll`. Preserve the existing `MoneyServer.ini` and all credentials.
2. Stop only the MoneyServer process, not ROBUST or region simulators.
3. Replace **`MoneyServer.dll`** in the MoneyServer `bin` directory with the binary from **MoneyServer-1.0.1-Server.zip**. Do not copy the packaged example INI over production settings.
4. Restart MoneyServer and confirm normal MySQL connectivity.
5. Verify the buy-currency HTTP endpoint is blocked: `curl -i http://127.0.0.1:8008/currency.php` (adjust host/port). Expect **HTTP 403**. This read-only check cannot purchase currency.
6. Verify balances, avatar transfers, free and paid object purchases, and any grid-specific payment flows. Review transaction history for unexpected currency purchases *before* patching.

## Compatibility and scope
- Target build: OpenSimulator 0.9.3.1 / .NET 8 (BloodMoon fork). Test before using with a different OpenSimulator build.
- The region module `OpenSim.Modules.Currency.dll` is **unchanged** from the compatible v1.0.0 source and need not be replaced **for this hotfix** if already on v1.0.0. Older region versions may require the full compatible region update from the release.
- The database implementation DLL `OpenSim.Data.MySQL.MySQLMoneyDataWrapper.dll` is not changed by the security fix.
- Blocks `/currency.php`, XML-RPC `getCurrencyQuote` and `buyCurrency` purchase routes. Normal money features remain enabled.
- All grids using the built-in viewer "Buy Currency" method will lose that checkout path until they deploy a separately payment-verified solution. **Do not install this hotfix if you rely on that payment flow without planning an alternative checkout.** It is intentionally fail-closed.
- No changes to BloodMoon's independent PayPal website credit flow; other grids' payment integrations must be validated individually.
- Firestorm may display a generic purchase-error message rather than the text of the rejection; this is expected.

## Operational notes
- Simply changing `CurrencyOnOff` does **not** close all the affected purchase paths on the vulnerable implementation.
- HTTP 403 protects `/currency.php`; other purchase routes have explicit denial responses. Check the relevant MoneyServer logs for `[CURRENCY SECURITY]`.
- The build ships compatible full packages for convenience, but only `MoneyServer.dll` needs replacement when upgrading an existing v1.0.0 deployment.
- Keep a rollback copy, but be aware that rolling back to v1.0.0 reopens the unpaid-purchase vulnerability.
