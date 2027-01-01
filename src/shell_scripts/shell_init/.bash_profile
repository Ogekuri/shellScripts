# shellScripts VERSION: 0.30.0
#
# ~/.bash_profile: executed by bash(1) for login shells.
#
# Is for making sure that both the things in .profile and .bashrc are loaded for login shells.
# For example, .bash_profile could be something simple like

if [ -r "$HOME/.profile" ]; then
    . "$HOME/.profile"
fi

if [[ $- == *i* ]]; then
    if [ -r "$HOME/.bashrc" ]; then
        . "$HOME/.bashrc"
    fi
    if [ -r "$HOME/.bash_info" ]; then
        . "$HOME/.bash_info"
    fi
fi
