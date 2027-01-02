param([switch]$Test)
$ErrorActionPreference = 'Stop'
Push-Location -LiteralPath $PSScriptRoot
try {
    $compiler = Join-Path $env:WINDIR 'Microsoft.NET\Framework64\v4.0.30319'
    if (!(Test-Path "$compiler\csc.exe")) { $compiler = Join-Path $env:WINDIR 'Microsoft.NET\Framework\v4.0.30319' }
    $flags = @('/nologo','/target:winexe','/platform:anycpu','/optimize+','/codepage:65001',
        '/out:MergeWildPet.exe','/win32icon:assets\app.ico','/main:MergeWildPet.Program',
        '/reference:System.Windows.Forms.dll,System.Drawing.dll,System.Xaml.dll,System.Web.Extensions.dll,System.Net.Http.dll',
        ('/lib:"'+$compiler+'\WPF"'), '/reference:WindowsBase.dll,PresentationCore.dll,PresentationFramework.dll',
        '/resource:src\Panel.xaml,Panel.xaml','/resource:..\..\LICENSE,LICENSE')
    # Build from the roster. Fail before compiling if any sheet is missing or the wrong size.
    Add-Type -AssemblyName System.Drawing
    function Get-SpriteResource($path, $name, $width, $height) {
        if (!(Test-Path -LiteralPath $path -PathType Leaf)) { throw "Missing sprite sheet: $path" }
        $image = [System.Drawing.Image]::FromFile((Resolve-Path -LiteralPath $path).Path)
        try {
            if ($image.Width -ne $width -or $image.Height -ne $height) {
                throw "$path must be $width x $height pixels"
            }
        } finally { $image.Dispose() }
        '/resource:"' + $path + '",' + $name
    }
    $roster = Import-Csv -LiteralPath assets\animals.tsv -Encoding UTF8 -Delimiter ([char]9) -Header Id,Zh,En,Biome,Gait,Anchor,Stride,Cycle
    if ($roster.Count -ne 122 -or ($roster.Id | Sort-Object -Unique).Count -ne 122) { throw 'Expected 122 distinct animals' }
    foreach ($animal in $roster) {
        $id = $animal.Id
        if ($id -cnotmatch '^[a-z][a-z0-9-]*$') { throw "Invalid animal ID: $id" }
        $base = if ($animal.Gait -in 'dart','glide','pulse','scuttle') { 'assets\animals' } else { '..\..\art\wildlife' }
        $flags += Get-SpriteResource "$base\$id.png" "animals/$id.png" 1024 112
        if ($id -eq 'fennec') {
            $flags += Get-SpriteResource 'assets\nap.png' 'nap.png' 512 56
        } else {
            $flags += Get-SpriteResource "..\..\art\sleep\$id.png" "sleep/$id.png" 512 56
        }
    }
    $habitats = $roster.Biome | Sort-Object -Unique
    foreach ($habitat in $habitats) {
        foreach ($layer in @('','-middle','-near','-edge')) {
            $name = $habitat + $layer + '.png'
            $flags += '/resource:"..\..\art\' + $name + '",scenes/' + $name
        }
    }
    foreach ($file in (Get-ChildItem -Path assets -File | Where-Object Name -ne 'nap.png' | Sort-Object FullName)) {
        $name = $file.FullName.Substring($PSScriptRoot.Length+1)
        $flags += '/resource:"' + $name + '",' + $name.Substring(7).Replace('\','/')
    }
    $flags += 'src\*.cs'
    if (!(Test-Path -LiteralPath out)) { New-Item -ItemType Directory out | Out-Null }
    Set-Content -LiteralPath out\build.rsp -Encoding UTF8 -Value $flags
    & "$compiler\csc.exe" '@out\build.rsp'
    if ($LASTEXITCODE -ne 0) { throw 'Build failed' }
    Get-Item .\MergeWildPet.exe | Select-Object FullName,Length
    if ($Test) {
        & "$compiler\csc.exe" /nologo /codepage:65001 /out:out\GitHubTests.exe /reference:System.Net.Http.dll,System.Web.Extensions.dll src\GitHub.cs tests\GitHubTests.cs
        if ($LASTEXITCODE -ne 0) { throw 'Test build failed' }
        & .\out\GitHubTests.exe
        if ($LASTEXITCODE -ne 0) { throw 'GitHub tests failed' }
        $probe = Start-Process -WindowStyle Hidden -FilePath .\MergeWildPet.exe -ArgumentList '--self-test' -Wait -PassThru
        Get-Content -Encoding UTF8 -LiteralPath .\out\check.txt
        if ($probe.ExitCode -ne 0) { throw 'Desktop checks failed' }
    }
} finally { Pop-Location }
