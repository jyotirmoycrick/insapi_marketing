; Simple installer script for Insapi Marketing Workspace
; Keeps setup current-user only and makes shortcut creation explicit.

!macro customInstallMode
  ; Avoid the all-users/UAC flow that can relaunch the assisted installer.
  StrCpy $isForceCurrentInstall "1"
!macroend

!macro customInstall
  SetShellVarContext current

  CreateShortCut "$DESKTOP\Insapi Marketing Workspace.lnk" \
    "$INSTDIR\Insapi Marketing Workspace.exe" \
    "" \
    "$INSTDIR\Insapi Marketing Workspace.exe" \
    0 \
    SW_SHOWNORMAL \
    "" \
    "Launch Insapi Marketing Workspace"
  ClearErrors
!macroend

!macro customUnInstall
  SetShellVarContext current
  Delete "$DESKTOP\Insapi Marketing Workspace.lnk"
!macroend
