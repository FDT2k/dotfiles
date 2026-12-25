# Read by every zsh (scripts, ssh commands, the session started by SDDM, from
# which Qtile and rofi inherit PATH): environment only, nothing printed.
typeset -U path
export PATH=$PATH:$HOME/.yarn/bin:$HOME/.cargo/bin:$HOME/bin
export PATH=$PATH:$HOME/.config/composer/vendor/bin
export PATH=$PATH:/var/lib/flatpak/exports/bin
export PATH="$HOME/.local/bin:$PATH"
