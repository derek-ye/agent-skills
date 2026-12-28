# Frontend engineering examples

Use the example closest to the decision at hand. Check the local contract
before applying it.

## What belongs in a shared column?

Two grids display the same amount. Reuse the existing currency formatter
after checking its units, rounding and handling of missing values. Share the
column if its display and editing behavior should stay aligned. One grid
might stage changes until submission while another saves immediately. Let
each grid implement `onCommit(rowId, amount)`. Passing the entire editor
would also expose unrelated operations such as deleting a row. If committing
requires several edits to succeed together, expose that operation as a unit.

## When should a draft reset?

Renaming “Rent” to “Office” leaves the record ID unchanged. Using the name
as a key could discard focus mid-edit or collide with another “Office”.
If switching records should reset all editor state, key the editor by ID.
A refetch of that ID should then preserve unsaved work. If only one field
should reset, update it at the triggering action and preserve the rest.
Use an effect for external synchronization, such as subscribing to updates
for the active record and unsubscribing when it changes.

## What does the query tell us?

For a list that allows cached results, follow one request through the UI.

| Observation | What the user sees |
| --- | --- |
| First request pending, no response yet | Loading indicator |
| Successful response with zero rows | Empty state with the first available action |
| Refetch pending with data for this same query | Previous result remains visible while refreshing |
| Request failed | Error and retry, with any usable previous result marked stale |

Defaulting missing data to `[]` too early can flash an invitation to create
a record before the first response. Check the query key before carrying data
across a filter or account change. Hide stale data if access has been revoked.

## Can a new user find the action?

A column menu can work perfectly once opened yet be invisible until hover.
Try the initial view without knowing where to point. Reuse the visible menu
trigger from sibling grids and check keyboard and touch access. If an action
is unavailable, make the reason reachable with those same input methods.

## What does the mock prove?

To exercise a failed rename, start with a realistic saved row, delay the
response and return the service's actual error shape. Check that the draft
survives and retry targets the same ID. A mock that always succeeds on retry
can show recovery in the UI. To prove the submitted ID, inspect the request.
