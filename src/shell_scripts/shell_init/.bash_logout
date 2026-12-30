# shellScripts VERSION: 0.29.0
# ~/.bash_logout: executed by bash(1) when login shell exits.

# when leaving the console clear the screen to increase privacy

case "$(tty 2>/dev/null)" in
    /dev/tty[0-9]*)
        if [ "${TERM:-dumb}" != dumb ] && command -v clear >/dev/null 2>&1; then
            clear
        fi
        ;;
esac
