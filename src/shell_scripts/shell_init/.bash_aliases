# shellScripts VERSION: 0.28.0
#
# Add some easy shortcuts for formatted directory listings and add a touch of color.
#

# enable color support of ls and also add handy aliases
if [ "${TERM:-dumb}" != dumb ] && command -v dircolors >/dev/null 2>&1; then
    export LS_OPTIONS='-GAFhk --color=auto'
    if [ -r "$HOME/.dir_colors" ]; then
        eval "$(dircolors -b "$HOME/.dir_colors")"
    fi
fi
alias ls='ls $LS_OPTIONS -hF'
alias ll='ls $LS_OPTIONS -lhF'
alias la='ls $LS_OPTIONS -alhF'
alias l='ls $LS_OPTIONS -lAhF'
alias dir='ls'

# Make some possibly destructive commands more interactive.
alias rm='rm -i'
alias mv='mv -i'
alias cp='cp -i'

# cd aliases
alias cd..="cd .."
alias ..="cd .."

# editor
alias vi="vim"
alias editor="vim"

# screen
alias sa="screen -a"
alias sr="screen -r"

# grep more user friendly by highlighting matches
alias grep='grep --color=auto'

# whois
alias whois='whois -p 43'

# fsck
alias fsck.ext3="fsck.ext3 -v -f -p -C 0"
alias fsck.ext3b="fsck.ext3 -v -f -p -c -C 0"

# sudo to change user
alias u='sudo -i -u'

alias duh="du -sh *"
alias dut="du -sh * | sort -gr | head -n 20"
