Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = oWS.SpecialFolders("Desktop") & "\英语单词助手.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = oWS.SpecialFolders("Desktop") & "\english-vocab-app\启动程序.bat"
oLink.WorkingDirectory = oWS.SpecialFolders("Desktop") & "\english-vocab-app"
oLink.Description = "English Vocabulary Assistant"
oLink.Save
