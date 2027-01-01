# shellScripts VERSION: 0.30.0
#
# ~/.profile: executed by Bourne-compatible login shells.
#
# Is for things that are not specifically related to Bash,
# like environment variables PATH and friends, and should be available anytime.

# User mask (only read for group and other).
umask 022

# Preserve editor choices configured by the account or the system.
if [ -z "${EDITOR:-}" ]; then
    if command -v editor >/dev/null 2>&1; then
        export EDITOR=editor
    elif command -v vi >/dev/null 2>&1; then
        export EDITOR=vi
    fi
fi

# Add existing local tool directories once. The last added path takes priority.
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
