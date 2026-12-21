set -ex
cd "$1"
python3 tools/strings/generate.py --catalog src/strings/en --headers gen --catalog-cpp gen/catalog.cpp --cat share/putgd/strings/en.cat --js gen/strings.js --sh gen/strings.sh --c-header gen/strings.h --python gen/strings.py

defs=-DOLD
src=""
if test -e src/core/ScrollSubpixel.cpp;then src=src/core/ScrollSubpixel.cpp;defs="";fi
g++ -O2 -std=c++20 -Isrc -Igen -ffunction-sections -fdata-sections $(pkg-config --cflags Qt6Core) -c src/core/ScrollTracker.cpp src/record/ScrollSession.cpp src/core/Log.cpp src/core/Strings.cpp gen/catalog.cpp $src
g++ -include algorithm -std=c++20 -O2 $defs -Isrc ../evidence/sim.cpp *.o -Wl,--gc-sections $(pkg-config --libs Qt6Core) -o sim
