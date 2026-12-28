# Source in Bash or Zsh to use the user-local SDKs for this session.
export DOTNET_ROOT="$HOME/.dotnet"
export PATH="$HOME/.cargo/bin:$DOTNET_ROOT:$HOME/Development/tizen-tools/bin:$PATH"
export PATH="$HOME/Development/flutter-tizen/bin:$HOME/Development/flutter-tizen/flutter/bin:$PATH"
export TIZEN_SDK="${TIZEN_SDK:-$HOME/tizen-studio}"
export PATH="$TIZEN_SDK/tools/ide/bin:$TIZEN_SDK/tools:$PATH"
