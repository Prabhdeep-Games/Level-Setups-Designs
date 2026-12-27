import unreal

actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
all_actors = actor_subsystem.get_all_level_actors()

print("HOUDINI_DEBUG: total actors in level:", len(all_actors))

target = None
for a in all_actors:
    label = a.get_actor_label()
    if "proceduralbridge" in label.lower() and "input" not in label.lower():
        print("HOUDINI_DEBUG: candidate ->", label, "| internal name:", a.get_name())
        target = a

if not target:
    print("HOUDINI_DEBUG: still no match. Listing every actor label:")
    for a in all_actors:
        print("HOUDINI_DEBUG:   label='%s' name='%s' class=%s" % (a.get_actor_label(), a.get_name(), a.get_class().get_name()))
else:
    print("HOUDINI_DEBUG: using actor:", target.get_actor_label())
    comps = target.get_components_by_class(unreal.SceneComponent)
    print("HOUDINI_DEBUG: total component count:", len(comps))
    for c in comps:
        cls = c.get_class().get_name()
        print("HOUDINI_DEBUG:  - class=%s name=%s" % (cls, c.get_name()))

    sm_comps = target.get_components_by_class(unreal.StaticMeshComponent)
    print("HOUDINI_DEBUG: StaticMeshComponent count:", len(sm_comps))
    for sc in sm_comps:
        sm = sc.static_mesh
        print("HOUDINI_DEBUG:   static mesh asset =", sm.get_name() if sm else "None")
        try:
            b = sc.get_local_bounds()
            print("HOUDINI_DEBUG:   bounds =", b)
        except Exception as e:
            print("HOUDINI_DEBUG:   bounds read failed:", e)

    houdini_comps = [c for c in comps if "Houdini" in c.get_class().get_name()]
    for hc in houdini_comps:
        print("HOUDINI_DEBUG: Houdini component class:", hc.get_class().get_name(), "name:", hc.get_name())
        for prop in ("bHasBeenCooked", "bHasBeenBaked", "bIsFullyLoaded", "bCookOnParameterChange", "bCookOnCurveChange"):
            try:
                v = hc.get_editor_property(prop)
                print("HOUDINI_DEBUG:    %s = %s" % (prop, v))
            except Exception:
                pass

print("HOUDINI_DEBUG: === done ===")
