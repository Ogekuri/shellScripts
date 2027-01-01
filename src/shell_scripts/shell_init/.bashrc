# shellScripts VERSION: 0.29.0
#
# ~/.bashrc: executed by bash(1) for non-login shells.
#
# Is for the configuring the interactive Bash usage, like Bash aliases,
# setting your favorite editor, setting the Bash prompt, etc.
#
# When an interactive shell that is not a login shell is started, bash reads and executes
# commands from /etc/bash.bashrc and ~/.bashrc, if these files exist. This may be
# inhibited by using the --norc option. The --rcfile file option will force bash to read
# and execute commands from file instead of /etc/bash.bashrc and ~/.bashrc.
#

# Add existing local tool directories once, also for non-login shells: graphical
# terminals (GNOME Terminal by default) never read ~/.profile, so ~/.local/bin
# created by `uv tool install` is added here. Idempotent with ~/.profile.
for shell_bin in /usr/local/bin "$HOME/.npm-global/bin" "$HOME/.opencode/bin" \
    "$HOME/.cargo/bin" "$HOME/.local/bin" "$HOME/bin"; do
    if [ -d "$shell_bin" ]; then
        case :$PATH: in
            *":$shell_bin:"*) ;;
            *) PATH="$shell_bin${PATH:+:$PATH}" ;;
        esac
    fi
done
unset shell_bin
export PATH

# If running interactively, then:
if [[ $- == *i* ]]; then

    # enable programmable completion features (you don't need to enable
    # this, if it's already enabled in /etc/bash.bashrc).
    #if [ -f /etc/bash_completion ]; then
    #	source /etc/bash_completion
    #fi

    # Add bash aliases.
    if [ -r "$HOME/.bash_aliases" ]; then
        . "$HOME/.bash_aliases"
    fi

    # Set a fancy prompt
    # export PS1='\u@\h:\w\$ '

    # Set the PS1 prompt (with colors)
    PROMPT_COLOR_NM="\[\033[0;38m\]" # WHITE  -> []
    PROMPT_COLOR_UI="\[\033[36;1m\]" # BLUE   -> user
    PROMPT_COLOR_AT="\[\033[0;37m\]" # GREY   -> @
    PROMPT_COLOR_HI="\[\033[0;31m\]" # RED    -> host
    PROMPT_COLOR_SI="\[\033[0;33m\]" # YELLOW -> :/path
    PROMPT_COLOR_PR="\[\033[32;1m\]" # GREEN  -> prompt
    PROMPT_COLOR_IN="\[\033[0m\]"    # NONE   -> text
    GIT_CLR_YELLOW=$'\001\033[38;5;226m\002'   # bright yellow
    GIT_CLR_RED=$'\001\033[31;1m\002'       # bright red
    GIT_CLR_GREEN=$'\001\033[92m\002'         # bright green

    git_prompt() {
        command -v git >/dev/null 2>&1 || return 0
        git rev-parse --is-inside-work-tree >/dev/null 2>&1 || return 0

        local b mark
        b=$(git symbolic-ref --quiet --short HEAD 2>/dev/null) \
          || b=$(git rev-parse --short HEAD 2>/dev/null) \
          || return 0

        if ! git diff --quiet --ignore-submodules -- 2>/dev/null \
           || ! git diff --cached --quiet --ignore-submodules -- 2>/dev/null; then
            mark="${GIT_CLR_RED}✘${GIT_CLR_YELLOW}"
        else
            mark="${GIT_CLR_GREEN}✔${GIT_CLR_YELLOW}"
        fi

        printf " ${GIT_CLR_YELLOW}(⎇ %s%s)" "$b" "$mark"
    }

    # Without Git
    # export PS1="${PROMPT_COLOR_NM}[ $PROMPT_COLOR_UI\u$PROMPT_COLOR_AT@$PROMPT_COLOR_HI\h$PROMPT_COLOR_SI:\w$PROMPT_COLOR_NM ] $PROMPT_COLOR_PR$ $PROMPT_COLOR_IN"

    # With Git
    export PS1="${PROMPT_COLOR_NM}[ $PROMPT_COLOR_UI\u$PROMPT_COLOR_AT@$PROMPT_COLOR_HI\h$PROMPT_COLOR_SI:\w\$(git_prompt)$PROMPT_COLOR_NM ] $PROMPT_COLOR_PR$ $PROMPT_COLOR_IN"

    # PuTTY fix for ACS lines in UTF-8 with NCURSES
    # Alternatively use KiTTY or PuTTY 0.71 or above
    #export NCURSES_NO_UTF8_ACS=1

    # If this is an xterm set the title to user@host:dir
    case ${TERM:-dumb} in
    xterm*)
        PROMPT_COMMAND='echo -ne "\033]0;${USER}@${HOSTNAME}: ${PWD}\007"'
        ;;
    *)
        ;;
    esac

    # Append commands to the bash command history file (~/.bash_history)
    # instead of overwriting it.
    shopt -s histappend
    export HISTSIZE=1000
    export HISTFILESIZE=2000
    export HISTCONTROL=ignoredups
fi
