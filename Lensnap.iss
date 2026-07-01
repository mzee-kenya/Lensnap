; Lensnap.iss
; Inno Setup script for Lensnap

[Setup]
AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890}}
AppName=Lensnap
AppVersion=1.0.0
AppPublisher=Lensnap
AppPublisherURL=https://github.com/mzee-kenya/lensnap
AppSupportURL=https://github.com/mzee-kenya/lensnap
AppUpdatesURL=https://github.com/mzee-kenya/lensnap
DefaultDirName={pf}\Lensnap
DefaultGroupName=Lensnap
AllowNoIcons=yes
OutputDir=installer
OutputBaseFilename=Lensnap_Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesInstallIn64BitMode=x64

[Files]
Source: "dist\Lensnap.exe"; DestDir: "{app}"

[Icons]
Name: "{group}\Lensnap"; Filename: "{app}\Lensnap.exe"
Name: "{autodesktop}\Lensnap"; Filename: "{app}\Lensnap.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop icon"; GroupDescription: "Additional icons:"; Flags: unchecked

[Run]
Filename: "{app}\Lensnap.exe"; Description: "Launch Lensnap"; Flags: postinstall nowait skipifsilent