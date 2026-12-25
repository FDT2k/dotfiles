# hooks.py - Qtile hook subscriptions

import os
import subprocess
import json
import libqtile
from libqtile import hook
from libqtile.lazy import lazy
from libqtile.log_utils import logger

from .workspaces import wsp, get_group_name


@hook.subscribe.screen_change
def screen_change(*_):
    # Replaces qtile's own reconfigure_screens hook (reconfigure_screens =
    # False in __init__.py). With no output at all (hibernation, xrandr),
    # qtile 0.37 keeps a bare Screen() without group: the next
    # reconfiguration and the state dump of a restart then fail on
    # screen.group. Drop such screens before reconfiguring.
    qtile = libqtile.qtile
    kept = [s for s in qtile.screens if hasattr(s, 'group')]
    if len(kept) != len(qtile.screens):
        logger.warning("dropping %d screen(s) without group", len(qtile.screens) - len(kept))
        if hasattr(qtile, 'current_screen') and qtile.current_screen not in kept:
            del qtile.current_screen
        qtile.screens = kept
    qtile.reconfigure_screens()


@hook.subscribe.client_new
def agroup(client):
    # 1) Check si qlaunch a demandé un groupe spécifique
    spawn_target = "/tmp/qtile_spawn_target"
    if os.path.exists(spawn_target):
        with open(spawn_target) as f:
            target = json.load(f)
        os.remove(spawn_target)
        group = target.get("group")
        if group:
            client.togroup(get_group_name(wsp['current'], group))
            return  # priorité au qlaunch, on skip le reste

    # replace class_name with the actual
    # class name of the app
    # you can use xprop to find it
    apps = {
        'VirtualBox Manager': 'o',
        'Mail': 'p',
        'discord': 'p',
        'spotify': 'i',
        'Spotify': 'i',
        'crx_edcmabgkbicempmpgmniellhbjopafjh': 's',
        'calendar.google.com': 's',
        'bia-manager-electron': 'd'
    }
    wm_class = client.window.get_wm_class()[0]
    group = apps.get(wm_class, None)
    logger.error("class %s %s", wm_class, group)
    if group:
        client.togroup(get_group_name(wsp['current'], group))


@hook.subscribe.startup
def autostart():
    home = os.path.expanduser('~/.config/qtile/autostart.sh')
    subprocess.call([home])


@lazy.function
def disable_mouse_focus(qtile):
    qtile.config.follow_mouse_focus = False


@lazy.function
def enable_mouse_focus(qtile):
    qtile.config.follow_mouse_focus = True
