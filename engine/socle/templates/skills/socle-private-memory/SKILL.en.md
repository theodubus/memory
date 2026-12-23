---
name: socle-private-memory
description: Work with the project's private memory, when the policy chooses one: where new content goes, moving a public entry to private, committing in companion mode, adding a private term, having a review before publication; and setting it up. Use before writing an entry, committing, merging or pushing in a project that has a private memory, and when the human wants one.
---

# The private memory

If the policy chooses one (`[private] mode`, in `.socle/policy.toml`), part
of the memory lives in a private zone, under memory/private/. The state says
whether it is available; unavailable, nothing is concluded about what
depends on it.

## Writing

- New content goes into the private zone for the layers the policy makes
  private: `socle new` does it by default.
- An instruction from the human about a given entry is followed with
  `socle new … --private` or `--public`.
- A new private name (an idea, a client) is added to the list of private
  terms; only the human removes one:

```sh
python3 .socle/socle private term <term>
```

## Moving a public entry to private

```sh
python3 .socle/socle private move <ID>
```

The public history keeps the old text: tell the human.

## Converting the whole public memory

Only once, before writing in private: the policy makes every layer private
(`[private] layers`), and a request the human approved, made in public, names
the command.

```sh
python3 .socle/socle private convert
```

It keeps the human's answers and their directives word for word, and the
identifiers of quoted lines (`>`) and quotation marks; it writes nothing if it
refuses. It names the
public files that cite an entry that became private: say the thing plainly
there, without its identifier, in the code too. In a new repository, run it
before the first commit, so that the memory is never public.

## Copying nothing to public

Nothing private is copied to public: neither a `P…` identifier, nor its
content, nor in a commit message, a pull request or a comment. The hooks
and the CI refuse a leak.

## Committing in companion mode

A private change is committed in the private repository, then the lock
moves forward in the public repository:

```sh
python3 .socle/socle private lock
```

The private repository is pushed before the public one, on a branch named
like its branch: the command that `private lock` gives, or the refusal of the
pre-push hook. Otherwise the CI does not find the commit of the lock, and it
disappears with the container.

The main branch of the private repository moves forward once the public branch
is merged, to the commit of its lock: that is where the human reads the memory.
The agent pushes it on its own, never forcing it; as long as it is behind, the
state gives the command.

When the public branch receives the default branch (`git merge origin/main`),
its lock conflicts: the private memory receives the commit of the other lock in
the same way, which the second command gives, then the lock moves forward and
enters the merge. Keeping only one of the two would lose what the other session
wrote.

```sh
git -C memory/private fetch origin
git show origin/main:.socle/private.lock
git -C memory/private merge <commit>
python3 .socle/socle private lock
```

A private number both sessions took is refused: `python3 .socle/socle renumber
<ID>` gives the branch's one the next free number.

## Reviewing a private batch

Its brief (`socle review`) carries its private entries: it is written outside
the repository, and nothing of it leaves, neither to GitHub nor to an outside
service.

## Finding the private repository again

The start clones it at the lock when it is missing, if the human gave its
address (the variable `SOCLE_PRIVE_DEPOT`, or `[private] repo` of the
policy). Refused in a cloud session: attach it to the session first, with the
right to push to it, then

```sh
python3 .socle/socle private recover
```

When the lock moves through the public repository, when resuming a handoff
for instance, the private memory follows it, never the other way round; if the
commit of the lock is lost, it takes the last one its repository has, and the
human is told:

```sh
python3 .socle/socle private extract
```

## Having a review before publication

If the policy requires a review (`[private] review`), show the human what
is leaving, then record their agreement with their exact text, at each push
or in batches:

```sh
python3 .socle/socle reviewed --relayed --by <name> --quote-file <file>
```

## A private request

Encrypted, it cannot be read on GitHub: give it in full in the
conversation.

## Setting it up

The agent does everything, except the CI access key, under a single approved
request.

1. The installer writes the mode and the layers in the policy, committing
   nothing: `python3 .socle/socle install --target . --private compagnon
   --private-layers all` (`all`, or the layers wanted).
2. The request, in public (`socle new request "…" --public --protected`): the
   private repository to create and its name, the layers, the protected files
   changed, and `socle private convert` if the project already has a memory.
3. Once approved, the private repository, empty, on the human's account: `gh
   api user/repos -f name=<name> -F private=true`; if refused, ask them for it.
   In a cloud session, attach it to the session, with the right to push to it.
4. Its setup, then the conversion (above):

```sh
python3 .socle/socle private setup --repo <address>
```

5. Commit and push, the private repository first. Give the human, as they are,
   the steps the command prints: the key, which they create and store alone, and
   the address to give their sessions.

`socle private install`, which also creates the key, is for the human only.
