set -eo pipefail
for v in base h263d3d6fa ship;do (
  cd "$v"
  flag=-DAVAIL
  if [ "$v" = base ];then flag="";fi
  g++ -std=c++20 -O1 -ffunction-sections -fdata-sections -Wl,--gc-sections -Igen -Isrc $flag ../evidence/bar.cpp src/record/ScrollBar.cpp src/core/StringsList.cpp Strings.o catalog.o Log.o $(pkg-config --cflags --libs Qt6Widgets) -o bar
  ./bar >../evidence/"$v".words
);done
cmp evidence/base.words evidence/h263d3d6fa.words
cmp evidence/ship.words evidence/h263d3d6fa.words
cat evidence/h263d3d6fa.words
