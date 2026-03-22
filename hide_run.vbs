Set WshShell = CreateObject("WScript.Shell")
' Get the directory of the current script
strPath = CreateObject("Scripting.FileSystemObject").GetParentFolderName(WScript.ScriptFullName)
' Run the batch file in the same directory
WshShell.Run chr(34) & strPath & "\run_bot.bat" & chr(34), 0
Set WshShell = Nothing
