# Special cases

## Another language is asked for, or the material is in one

Say that the checklist and its questions come in English only, and go on in English.

## Code cannot run

Build the same checklist by reading `references/master-list.csv` and the rules in the header of `scripts/build_checklist.py`. Give it in the conversation as one table per section, with the columns Item, Description, Owner and Applies, and say that the Excel file needs code execution switched on.

Above the tables, show what the Release sheet holds: the release name, the release category, the tech readiness date and the GTM readiness date as [yours to set], the meaning of the three labels, and that every item starts at "Not started".

## The script stops with an error

Show the user what it printed.

- A package is missing: ask whether to install it, and install it only on a yes. On a no, give the tables as under "Code cannot run".
- A file is already at the place agreed: say so, and ask whether to replace it or to use another name.
- Anything else: correct the argument or the answer it names, and run it again.

## A change after delivery

- An item added, renamed or removed: make the change in a copy of `references/master-list.csv`, never in the original, and run the script again with `--master` and that copy.
- A changed category or answer: run the script again with the new one.

Each new run sets every status back to "Not started". Say so before you run it, and agree the file name first, as step 5 says.
