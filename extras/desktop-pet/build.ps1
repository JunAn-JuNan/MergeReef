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
    # Share the website's artwork without copying it into the optional app.
    foreach ($file in (Get-ChildItem -Path ..\..\art\wildlife -Filter *.png -File | Sort-Object Name)) {
        $flags += '/resource:"..\..\art\wildlife\' + $file.Name + '",animals/' + $file.Name
    }
    # The desktop fox curls up in its own tail. Other species can use the
    # eight-frame nap sheets when the optional art is present in a checkout.
    if (Test-Path -LiteralPath ..\..\art\sleep) {
        foreach ($file in (Get-ChildItem -Path ..\..\art\sleep -Filter *.png -File | Sort-Object Name)) {
            if ($file.BaseName -ne 'fennec') {
                $flags += '/resource:"..\..\art\sleep\' + $file.Name + '",sleep/' + $file.Name
            }
        }
    }
    $habitats = Get-Content -LiteralPath assets\animals.tsv -Encoding UTF8 |
        ForEach-Object { $_.Split([char]9)[3] } | Sort-Object -Unique
    foreach ($habitat in $habitats) {
        foreach ($layer in @('','-middle','-near','-edge')) {
            $name = $habitat + $layer + '.png'
            $flags += '/resource:"..\..\art\' + $name + '",scenes/' + $name
        }
    }
    foreach ($file in (Get-ChildItem -Path assets -Recurse -File | Sort-Object FullName)) {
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
