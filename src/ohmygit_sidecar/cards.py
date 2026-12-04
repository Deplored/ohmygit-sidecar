from dataclasses import dataclass


@dataclass
class Card:
    command: str
    description: str

OPS: dict[str, Card] = {
    "init": Card("git init", "Drag this card into the empty space above to initialize the time machine!"),
    "clone": Card("git clone ../[remote] .", "Create your own copy of someone else's repo."),
    "config-name": Card("git config --global user.name [string]", "Set your name."),
    "config-email": Card("git config --global user.email [string]", "Set your email address."),
    "checkout": Card("git checkout [commit, ref]", "Drag this card to a commit or to a branch to travel to it!"),
    "checkout-file": Card("git checkout [file]", "Reset changes in a local file."),
    "checkout-from": Card("git checkout [commit, ref] [file]", "Get the file contents from the specified commits, and reset both the working directory, as well as the index, to it."),
    "commit-a": Card("git commit -a", "Make a new commit, after automatically adding all changes to the index. You'll be asked to enter a short description of what you changed."),
    "commit-auto": Card("git add .; git commit", "Make a new commit containing your current environment! Type in a description of what changed!"),
    "merge": Card("git merge [commit, ref]", "Merge the specified timeline into yours. If necessary, will create a merge commit."),
    "merge-abort": Card("git merge --abort", "Abort the current merge attempt, and reconstruct the previous state."),
    "rebase": Card("git rebase [commit]", "Put the events in your current timeline on top of the specified one."),
    "pull": Card("git pull", "Get someone else's version of the current timeline, and try to merge it into yours."),
    "fetch": Card("git fetch [remote]", "Get a someone else's version of the current timeline."),
    "push": Card("git push", "Give the current timeline to someone else."),
    "rebase-interactive": Card("git rebase -i [commit]", "Make changes to the events in your current timeline, back to the commit you drag this to."),
    "rebase-continue": Card("git rebase --continue", "Continue the current rebasing process."),
    "reset-hard": Card("git reset --hard [commit]", "Move the branch you're on to the specified commit."),
    "reset": Card("git reset [commit]", "Jump to the commit, and update the index. Keep the current environment."),
    "reset-file": Card("git reset [file]", "Reset the index version of a file to the version in the commit you're on."),
    "cherry-pick": Card("git cherry-pick [commit]", "Repeat the specified action on top of your current timeline."),
    "revert": Card("git revert [commit]", "Make a new commit that reverts the changes of the specified commit."),
    "bisect-start": Card("git bisect start", "Start looking for the commit where things got bad."),
    "bisect-good": Card("git bisect good", "State that the current commit is good! When you're automatically transferred, keep playing the `good` and `bad` cards!"),
    "bisect-bad": Card("git bisect bad", "State that the current commit is bad! When you're automatically transferred, keep playing the `good` and `bad` cards!"),
    "add": Card("git add [file]", "Update the index version of the file to its current real content."),
    "rm": Card("git rm [file]", "Delete a file both in the working directory, as well as the index."),
    "commit": Card("git commit", "Make a commit from the current index."),
    "show": Card("git show [commit]", "Show what changed in the commit."),
    "branch": Card("git branch [string]", "Create a new branch at your current location."),
    "branch-delete": Card("git branch -D [ref]", "Delete a branch."),
    "reflog": Card("git reflog [ref, head]", "Display a log of where the ref pointed to in the past."),
    "file-new": Card("touch [string]", "Create a new file."),
    "file-delete": Card("rm [file]", "Delete a file."),
    "file-rename": Card("mv [file] [string]", "Rename a file."),
    "file-copy": Card("cp [file] [string]", "Make a copy of a file.")
}



def format(cards: str) -> str:
    return '\n'.join([transform(card) for card in cards.split()])

def transform(card: str) -> str:
    known = OPS.get(card, None)
    if known:
        return f"- {known.command} ({known.description})"
    else:
        return card
