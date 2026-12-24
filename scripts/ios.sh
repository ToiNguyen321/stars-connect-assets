#!/bin/sh
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$root/downloads"
cd "${1:-$root/../InfiniteSky}/Builds"
test -f iOS-Journey20/Unity-iPhone.xcworkspace/contents.xcworkspacedata
test -f iOS-Journey20/Unity-iPhone.xcodeproj/project.pbxproj
tmp=$(mktemp -d)
zip -qry "$tmp/Xcode.zip" iOS-Journey20 -x '*/xcuserdata/*' '*/.DS_Store' '*/xcuserdata/'
mv "$tmp/Xcode.zip" "$root/downloads/Stars-Connect-iOS-Xcode.zip"
rmdir "$tmp"
