# Screenshots tools/brand/out/*.html into the site's PNG icons with headless Edge.
# Run from anywhere after build.py.
$repo = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$out  = Join-Path $PSScriptRoot 'out'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$jobs = @(
    @{ html = 'favicon-32.html';       png = 'favicon-32.png';         w = 32;   h = 32  },
    @{ html = 'apple-touch-icon.html'; png = 'apple-touch-icon.png';   w = 180;  h = 180 },
    @{ html = 'og-image.html';         png = 'assets\og-image.png';    w = 1200; h = 630 }
)
# itch.io kit from itch.py
foreach ($n in @(@('banner', 960, 200), @('avatar', 512, 512), @('background', 192, 192), @('divider', 960, 32),
                 @('header-pixelheim', 960, 200), @('header-putus', 960, 200), @('header-nusapura', 960, 200))) {
    $jobs += @{ html = "itch\$($n[0]).svg"; png = "assets\brand\itch\$($n[0]).png"; w = $n[1]; h = $n[2] }
}
New-Item -ItemType Directory -Force (Join-Path $repo 'assets\brand\itch') | Out-Null
foreach ($j in $jobs) {
    $src = 'file:///' + ((Join-Path $out $j.html) -replace '\\', '/')
    $dst = Join-Path $repo $j.png
    $a = @('--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000',
              '--virtual-time-budget=4000', "--user-data-dir=$env:TEMP\fenderio-brand-edge",
              "--screenshot=`"$dst`"", "--window-size=$($j.w),$($j.h)", "`"$src`"")
    Start-Process $edge -ArgumentList $a -Wait
    Write-Host "$($j.png)"
}
