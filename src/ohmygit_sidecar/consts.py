ENCODING = 'utf-8'

GIT_CONFIG = """[user]
	email = you@time.agency
	name = You
[init]
	templateDir = ""
	defaultBranch = main
[log]
	decorate = true
[advice]
	detachedHead = false
[receive]
	denyCurrentBranch = ignore
[commit]
	gpgsign = false
[pull]
	rebase = false
"""

GIT_CONFIG_COMMANDS="""git config user.email you@time.agency
git config user.name You
git config log.decorate true
git config advice.detachedHead false
git config receive.denyCurrentBranch ignore
git config commit.gpgsign false
git config pull.rebase false"""

PROJECT_PATH_TEMPLATE = "$projectpath"
