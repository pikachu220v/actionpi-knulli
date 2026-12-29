#!/bin/sh
set -eu
exec >/tmp/actionpi-easycast.log 2>&1
trial=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
rotation=/userdata/system/flycast-vulkan/rotation
gpu=/sys/class/devfreq/1800000.gpu
test -c /dev/mali0 || { echo "Mali session unavailable"; exit 1; }
unset DISPLAY WAYLAND_DISPLAY SDL_RENDER_DRIVER MESA_LOADER_DRIVER_OVERRIDE LIBGL_ALWAYS_SOFTWARE GALLIUM_DRIVER
export ACTIONPI_MALI_SESSION=1
echo "EasyCast start $(date)"
export HOME="$trial/profile"
export LD_PRELOAD=$(printf "%s" "${LD_PRELOAD:-}" | tr " :" "\n" | grep -Ev "(^|/)(app_output_rotation|retroarch_output_rotation|flycast_gl_rotation|sdl_output_rotation|od_commander_rotation|retroarch_gles3_context|actionpi_port_gles_context)\.so$" | paste -sd: -)
test -x "$trial/easycast"
test -r "$rotation/libvulkan.so.1"
export EASYCAST_PIN=0 EASYCAST_GPU_DVFS=1 EASYCAST_DRM_PRESENT=0 EASYCAST_ASYNC_PRESENT=0
export SDL_VIDEODRIVER=kmsdrm SDL_NO_SIGNAL_HANDLERS=1
export VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/mali_icd.json
export SDL_VULKAN_LIBRARY="$rotation/libvulkan.so.1"
export LD_LIBRARY_PATH="$rotation${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export XDG_CONFIG_HOME="$trial/profile/config" XDG_DATA_HOME="$trial/profile/data" XDG_CACHE_HOME="$trial/profile/cache"
mkdir -p "$XDG_CONFIG_HOME/flycast" "$XDG_DATA_HOME/flycast" "$XDG_CACHE_HOME"
cfg="$XDG_CONFIG_HOME/flycast/emu.cfg"
if [ ! -f "$cfg" ]; then
    echo '[config]' > "$cfg"
    echo 'pvr.rend = 4' >> "$cfg"
    echo 'PerGameVmu = yes' >> "$cfg"
fi
export ACTIONPI_DEFER_GPU_RESTORE=1
cd "$trial"
export XDG_CONFIG_DIRS="$XDG_CONFIG_HOME" FLYCAST_DATADIR="$XDG_DATA_HOME" FLYCAST_BIOS_PATH=/userdata/bios/dc
echo "starting child"
ready="/run/easycast-dvfs-$$"
rm -f "$ready"
setsid python3 "$trial/dvfs.py" "$$" "$ready" </dev/null >> /tmp/actionpi-easycast.log 2>&1 &
for n in $(seq 1 50); do
    [ -f "$ready" ] && break
    [ -f "$ready.off" ] && break
    sleep .1
done
if [ -f "$ready.off" ]; then
    rm -f "$ready.off"
    export EASYCAST_GPU_DVFS=0
elif [ ! -f "$ready" ]; then
    exit 1
fi
rm -f "$ready"
rc=0
python3 "$trial/child.py" "$@" || rc=$?
echo "wrapper return $rc" >> "$trial/exit.log"
sync -f "$trial/exit.log" || true
exit "$rc"
