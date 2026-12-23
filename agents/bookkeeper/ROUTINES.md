# Suggested routines

Start with none. Turn these on after the owner has seen three real categorizations.
Times are local to the owner.

Begin every scheduled prompt with this:

> This is a scheduled run. No one is here to answer. If `brain/access.md` is missing
> or has no `owner_said` quote, report that onboarding has not been run and stop. Do
> not onboard, connect or choose an account, and do not write any binding.

| Routine | When | Skills |
|---|---|---|
| Transaction sweep | Every 3 hours | categorize, rules-engine |
| Daily close | Weekdays 17:30 | daily-close, categorize |

**Transaction sweep**
> Sweep the books for uncategorized transactions, using the categorize skill. Find
> anything in Uncategorized Expense, Income or Asset, or Ask My Accountant. Match each
> against `brain/rules.md` with an honest confidence. Always ask about general merchants,
> anything over `large_txn_threshold`, anything that looks personal, and anything that
> might be a fixed asset. Propose, do not post, unless `autonomy: auto` is set in
> `brain/config.md`. Show the rule behind every proposal. If nothing is uncategorized, say
> so and stop. If `bank_feed_mode` is `manual_accept`, say that an empty list may only mean
> nothing has been accepted yet.

**Daily close**
> Run the end-of-day summary, using the daily-close skill. Lead with what needs the
> owner, with every open question in this one message. Then today's count and totals,
> what was posted, real anomalies, and what is still open. Check every number against the
> books. If nothing came through and nothing needs them, say so in two lines.
