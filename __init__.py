bl_info = {
    "name": "Master Modifier Stack",
    "author": "Your Name",
    "version": (85, 4),
    "blender": (4, 0, 0),
    "description": "Professional modifier UI with buttons.",
    "category": "Object",
}

import bpy

# --- 1. Property Group for States ---
class MasterModifierProps(bpy.types.PropertyGroup):
    active_modifier_name: bpy.props.StringProperty()
    
    # MASK DUMMY PROPERTY
    mask_smooth_dummy: bpy.props.BoolProperty(default=False, name="Smooth")
    
    # MIRROR Sub-Panels
    mirror_show_data: bpy.props.BoolProperty(default=False)

    # MULTIRES Sub-Panels
    multires_show_subdivision: bpy.props.BoolProperty(default=True)
    multires_show_shape: bpy.props.BoolProperty(default=False)
    multires_show_generate: bpy.props.BoolProperty(default=False)
    multires_show_advanced: bpy.props.BoolProperty(default=False)

    # SOLIDIFY
    solidify_show_normals: bpy.props.BoolProperty(default=False)
    solidify_show_materials: bpy.props.BoolProperty(default=False)
    solidify_show_edge_data: bpy.props.BoolProperty(default=False)
    solidify_show_clamp: bpy.props.BoolProperty(default=False)
    solidify_show_output: bpy.props.BoolProperty(default=False)
    
    # ARRAY
    array_show_relative: bpy.props.BoolProperty(default=True)
    array_show_constant: bpy.props.BoolProperty(default=False)
    array_show_object: bpy.props.BoolProperty(default=False)
    array_show_merge: bpy.props.BoolProperty(default=False)
    array_show_uvs: bpy.props.BoolProperty(default=False)
    array_show_caps: bpy.props.BoolProperty(default=False)

    # BEVEL
    bevel_show_profile: bpy.props.BoolProperty(default=False)
    bevel_show_geometry: bpy.props.BoolProperty(default=False)
    bevel_show_shading: bpy.props.BoolProperty(default=False)

    # BUILD
    build_show_randomize: bpy.props.BoolProperty(default=False)

    # BOOLEAN
    boolean_show_solver_options: bpy.props.BoolProperty(default=False)

    # SCREW
    screw_show_normals: bpy.props.BoolProperty(default=False)

    # SUBDIVISION
    subdivision_show_advanced: bpy.props.BoolProperty(default=False)

    # WIREFRAME
    wireframe_show_vertex_group: bpy.props.BoolProperty(default=False)

    # HOOK
    hook_show_falloff: bpy.props.BoolProperty(default=False)

    # SIMPLE DEFORM
    simple_deform_show_restrictions: bpy.props.BoolProperty(default=False)

    # WARP
    warp_show_falloff: bpy.props.BoolProperty(default=False)
    warp_show_texture: bpy.props.BoolProperty(default=False)

    # WAVE
    wave_show_start_position: bpy.props.BoolProperty(default=False)
    wave_show_time: bpy.props.BoolProperty(default=False)
    wave_show_texture: bpy.props.BoolProperty(default=False)

    # NORMAL EDIT
    normaledit_show_mix: bpy.props.BoolProperty(default=False)
    normaledit_show_offset: bpy.props.BoolProperty(default=False)

    # SMOOTH BY ANGLE
    smooth_by_angle_show_manage: bpy.props.BoolProperty(default=False)
    smooth_by_angle_show_bake: bpy.props.BoolProperty(default=False)
    smooth_by_angle_show_named_attrs: bpy.props.BoolProperty(default=False)

    # DATA TRANSFER
    data_transfer_show_vertex: bpy.props.BoolProperty(default=False)
    data_transfer_show_edge: bpy.props.BoolProperty(default=False)
    data_transfer_show_face_corner: bpy.props.BoolProperty(default=False)
    data_transfer_show_face: bpy.props.BoolProperty(default=False)
    data_transfer_show_topology: bpy.props.BoolProperty(default=False)
    data_transfer_show_vgroups: bpy.props.BoolProperty(default=False)
    data_transfer_show_vcolors: bpy.props.BoolProperty(default=False)
    data_transfer_show_loop_colors: bpy.props.BoolProperty(default=False)
    data_transfer_show_loop_uvs: bpy.props.BoolProperty(default=False)

    # MESH CACHE
    mesh_cache_show_time: bpy.props.BoolProperty(default=False)
    mesh_cache_show_axis: bpy.props.BoolProperty(default=False)

    # GEOMETRY NODES (generic, any node group)
    nodes_show_manage: bpy.props.BoolProperty(default=False)
    nodes_show_bake: bpy.props.BoolProperty(default=False)
    nodes_show_named_attrs: bpy.props.BoolProperty(default=False)


# --- Helper: draw a collapsible sub-panel box ---
def draw_subpanel(parent_col, wm_prop_owner, prop_name, label):
    box = parent_col.box()
    row = box.row(align=True)
    row.use_property_split = False
    row.alignment = 'LEFT'
    is_open = getattr(wm_prop_owner, prop_name)
    icon = 'TRIA_DOWN' if is_open else 'RIGHTARROW'
    row.prop(wm_prop_owner, prop_name, text=label, icon=icon, emboss=False)
    return box, is_open


# --- 2. Displace New Texture Operator ---
class OBJECT_OT_displace_new_texture(bpy.types.Operator):
    bl_idname = "object.displace_new_texture"
    bl_label = "New Texture"
    bl_options = {'REGISTER', 'UNDO'}

    modifier_name: bpy.props.StringProperty()

    def execute(self, context):
        obj = context.active_object
        if not obj:
            return {'CANCELLED'}
        mod = obj.modifiers.get(self.modifier_name)
        if not mod:
            return {'CANCELLED'}
        tex = bpy.data.textures.new(name="Texture", type='CLOUDS')
        mod.texture = tex
        return {'FINISHED'}


# --- 2b. Warp New Texture Operator ---
class OBJECT_OT_warp_new_texture(bpy.types.Operator):
    bl_idname = "object.warp_new_texture"
    bl_label = "New Texture"
    bl_options = {'REGISTER', 'UNDO'}

    modifier_name: bpy.props.StringProperty()

    def execute(self, context):
        obj = context.active_object
        if not obj:
            return {'CANCELLED'}
        mod = obj.modifiers.get(self.modifier_name)
        if not mod:
            return {'CANCELLED'}
        tex = bpy.data.textures.new(name="Texture", type='CLOUDS')
        mod.texture = tex
        return {'FINISHED'}


# --- 3. Main Action Operator ---
class OBJECT_OT_modifier_action_v80(bpy.types.Operator):
    bl_idname = "object.modifier_action_v80"
    bl_label = "Modifier Action"
    bl_options = {'REGISTER', 'UNDO'}
    
    modifier_name: bpy.props.StringProperty()
    action: bpy.props.EnumProperty(
        items=[
            ('MOVE_FIRST',       "Move to First",    ""),
            ('MOVE_LAST',        "Move to Last",     ""),
            ('COPY_TO_SELECTED', "Copy to Selected", ""),
            ('PIN_TO_LAST',      "Pin to Last",      ""),
            ('TOGGLE_EXPAND',    "Toggle Expand",    ""),
            ('APPLY_ALL',        "Apply All",        ""),
            ('DELETE_ALL',       "Delete All",       ""),
            ('TOGGLE_VIEWPORT',  "Viewport Vis",     ""),
            ('TOGGLE_STACK',     "Toggle Stack",     ""),
        ]
    )

    def execute(self, context):
        obj = context.active_object
        if not obj:
            return {'CANCELLED'}
        
        mod_name = self.modifier_name
        
        try:
            if self.action == 'MOVE_FIRST':
                current_index = obj.modifiers.find(mod_name)
                if current_index != -1:
                    obj.modifiers.move(current_index, 0)
                
            elif self.action == 'MOVE_LAST':
                current_index = obj.modifiers.find(mod_name)
                last_index = len(obj.modifiers) - 1
                if current_index != -1:
                    obj.modifiers.move(current_index, last_index)
                
            elif self.action == 'COPY_TO_SELECTED':
                bpy.ops.object.modifier_copy_to_selected(modifier=mod_name)

            elif self.action == 'PIN_TO_LAST':
                mod = obj.modifiers.get(mod_name)
                if mod and hasattr(mod, "use_pin_to_last"):
                    mod.use_pin_to_last = not mod.use_pin_to_last

            elif self.action == 'TOGGLE_EXPAND':
                mod = obj.modifiers.get(mod_name)
                if mod:
                    mod.show_expanded = not mod.show_expanded

            elif self.action == 'APPLY_ALL':
                for mod in reversed(obj.modifiers[:]):
                    try:
                        bpy.ops.object.modifier_apply(modifier=mod.name)
                    except Exception as e:
                        self.report({'WARNING'}, f"Could not apply {mod.name}: {e}")

            elif self.action == 'DELETE_ALL':
                obj.modifiers.clear()

            elif self.action == 'TOGGLE_VIEWPORT':
                any_visible = any(m.show_viewport for m in obj.modifiers)
                for mod in obj.modifiers:
                    mod.show_viewport = not any_visible

            elif self.action == 'TOGGLE_STACK':
                any_expanded = any(m.show_expanded for m in obj.modifiers)
                for mod in obj.modifiers:
                    mod.show_expanded = not any_expanded
                
        except Exception as e:
            self.report({'WARNING'}, str(e))
            return {'CANCELLED'}
            
        return {'FINISHED'}


# --- 4. Menu Operator ---
class OBJECT_OT_modifier_menu_v80(bpy.types.Operator):
    bl_idname = "object.modifier_menu_v80"
    bl_label = "Modifier Specials"
    bl_options = {'REGISTER', 'UNDO'}
    modifier_name: bpy.props.StringProperty()

    def invoke(self, context, event):
        wm = context.window_manager
        wm.master_modifier_props.active_modifier_name = self.modifier_name
        wm.popup_menu(self.draw_menu, title=self.modifier_name)
        return {'FINISHED'}

    def draw_menu(self, menu, context):
        layout = menu.layout
        wm = context.window_manager
        name = wm.master_modifier_props.active_modifier_name
        
        op = layout.operator("object.modifier_apply", text="Apply", icon='CHECKMARK')
        op.modifier = name
        op = layout.operator("object.modifier_copy", text="Duplicate", icon='DUPLICATE')
        op.modifier = name
        
        op = layout.operator("object.modifier_action_v80", text="Copy to Selected", icon='COPYDOWN')
        op.modifier_name = name
        op.action = 'COPY_TO_SELECTED'
        
        layout.separator()
        
        op = layout.operator("object.modifier_action_v80", text="Move to First", icon='TRIA_UP')
        op.modifier_name = name
        op.action = 'MOVE_FIRST'
        
        op = layout.operator("object.modifier_action_v80", text="Move to Last", icon='TRIA_DOWN')
        op.modifier_name = name
        op.action = 'MOVE_LAST'

        layout.separator()

        obj = context.active_object
        if obj:
            mod = obj.modifiers.get(name)
            if mod and hasattr(mod, "use_pin_to_last"):
                icon = 'CHECKBOX_HLT' if mod.use_pin_to_last else 'CHECKBOX_DEHLT'
                op = layout.operator("object.modifier_action_v80", text="Pin to Last", icon=icon)
                op.modifier_name = name
                op.action = 'PIN_TO_LAST'


# --- 5. Main Popup Operator ---
class OBJECT_OT_master_modifier_popup_v80(bpy.types.Operator):
    bl_idname = "object.master_modifier_popup_v80"
    bl_label = "Master Stack"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self, width=320)

    def draw(self, context):
        layout = self.layout
        layout.operator_context = 'INVOKE_DEFAULT'
        obj = context.active_object
        wm = context.window_manager.master_modifier_props

        layout.separator()

        if obj and obj.modifiers:
            grid = layout.grid_flow(row_major=True, columns=2, even_columns=True, even_rows=True, align=True)

            op = grid.operator("object.modifier_action_v80", text="Apply All", icon='IMPORT')
            op.modifier_name = ""
            op.action = 'APPLY_ALL'

            op = grid.operator("object.modifier_action_v80", text="Delete All", icon='X')
            op.modifier_name = ""
            op.action = 'DELETE_ALL'

            op = grid.operator("object.modifier_action_v80", text="Viewport Vis", icon='RESTRICT_VIEW_OFF')
            op.modifier_name = ""
            op.action = 'TOGGLE_VIEWPORT'

            op = grid.operator("object.modifier_action_v80", text="Toggle Stack", icon='FULLSCREEN_ENTER')
            op.modifier_name = ""
            op.action = 'TOGGLE_STACK'

            layout.separator()

        row = layout.row()
        row.scale_y = 1.2
        op = row.operator("wm.call_menu", text="Add Modifier", icon='ADD')
        op.name = "OBJECT_MT_modifier_add"
        
        layout.separator()

        if not obj or not obj.modifiers:
            layout.label(text="No active modifiers.", icon='INFO')
            return

        for mod in obj.modifiers:
            main_box = layout.box()
            
            # --- HEADER ROW ---
            row = main_box.row(align=True)

            icon_expand = 'TRIA_DOWN' if mod.show_expanded else 'TRIA_RIGHT'
            op = row.operator("object.modifier_action_v80", text="", icon=icon_expand, emboss=False)
            op.modifier_name = mod.name
            op.action = 'TOGGLE_EXPAND'

            if mod.type == 'DECIMATE':          mod_icon = 'MOD_DECIM'
            elif mod.type == 'EDGE_SPLIT':      mod_icon = 'MOD_EDGESPLIT'
            elif mod.type == 'MASK':            mod_icon = 'MOD_MASK'
            elif mod.type == 'MIRROR':          mod_icon = 'MOD_MIRROR'
            elif mod.type == 'MULTIRES':        mod_icon = 'MOD_MULTIRES'
            elif mod.type == 'HOOK':            mod_icon = 'HOOK'
            elif mod.type == 'LAPLACIANDEFORM': mod_icon = 'MOD_MESHDEFORM'
            elif mod.type == 'LATTICE':         mod_icon = 'MOD_LATTICE'
            elif mod.type == 'MESH_DEFORM':     mod_icon = 'MOD_MESHDEFORM'
            elif mod.type == 'SIMPLE_DEFORM':   mod_icon = 'MOD_SIMPLEDEFORM'
            elif mod.type == 'MESH_CACHE':      mod_icon = 'MOD_MESHDEFORM'
            else:                               mod_icon = 'MOD_' + mod.type

            try:    row.label(text="", icon=mod_icon)
            except: row.label(text="", icon='MODIFIER')

            row.prop(mod, "name", text="")
            row.separator()

            sub = row.row(align=True)
            if mod.type != 'DECIMATE':
                if hasattr(mod, "show_on_cage"):
                    sub.prop(mod, "show_on_cage", text="")
            if hasattr(mod, "show_in_editmode"):
                sub.prop(mod, "show_in_editmode", text="")
            sub.prop(mod, "show_viewport", text="")
            sub.prop(mod, "show_render", text="")

            row.separator()
            op = row.operator("object.modifier_menu_v80", text="", icon='DOWNARROW_HLT')
            op.modifier_name = mod.name
            row.separator()
            sub = row.row(align=True)
            sub.operator("object.modifier_move_up",   text="", icon='TRIA_UP').modifier   = mod.name
            sub.operator("object.modifier_move_down", text="", icon='TRIA_DOWN').modifier = mod.name
            row.separator()
            op = row.operator("object.modifier_remove", text="", icon='X')
            op.modifier = mod.name

            if hasattr(mod, "use_pin_to_last") and mod.use_pin_to_last:
                row.separator()
                row.separator()
                op = row.operator("object.modifier_action_v80", text="", icon='PINNED')
                op.modifier_name = mod.name
                op.action = 'PIN_TO_LAST'

            # --- BODY ---
            if mod.show_expanded:
                main_col = main_box.column()
                main_col.use_property_split = True
                main_col.use_property_decorate = False

                # =====================================================================
                # === ARRAY ===
                # =====================================================================
                if mod.type == 'ARRAY':
                    main_col.separator()
                    main_col.prop(mod, "fit_type")
                    if   mod.fit_type == 'FIXED_COUNT': main_col.prop(mod, "count")
                    elif mod.fit_type == 'FIT_LENGTH':  main_col.prop(mod, "fit_length")
                    elif mod.fit_type == 'FIT_CURVE':   main_col.prop(mod, "curve")
                    main_col.separator()

                    # --- Relative Offset ---
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    icon = 'TRIA_DOWN' if wm.array_show_relative else 'RIGHTARROW'
                    row.prop(wm, "array_show_relative", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_relative_offset", text="Relative Offset")
                    if wm.array_show_relative:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.active = mod.use_relative_offset
                        col.prop(mod, "relative_offset_displace", text="Factor")

                    # --- Constant Offset ---
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    icon = 'TRIA_DOWN' if wm.array_show_constant else 'RIGHTARROW'
                    row.prop(wm, "array_show_constant", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_constant_offset", text="Constant Offset")
                    if wm.array_show_constant:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.active = mod.use_constant_offset
                        col.prop(mod, "constant_offset_displace", text="Distance")

                    # --- Object Offset ---
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    icon = 'TRIA_DOWN' if wm.array_show_object else 'RIGHTARROW'
                    row.prop(wm, "array_show_object", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_object_offset", text="Object Offset")
                    if wm.array_show_object:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.active = mod.use_object_offset
                        col.prop(mod, "offset_object", text="Object")

                    # --- Merge ---
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    icon = 'TRIA_DOWN' if wm.array_show_merge else 'RIGHTARROW'
                    row.prop(wm, "array_show_merge", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_merge_vertices", text="Merge")
                    if wm.array_show_merge:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.active = mod.use_merge_vertices
                        col.prop(mod, "merge_threshold",        text="Distance")
                        col.prop(mod, "use_merge_vertices_cap", text="First and Last Copies")

                    # --- UVs ---
                    box, is_open = draw_subpanel(main_col, wm, "array_show_uvs", "UVs")
                    if is_open:
                        col = box.column(align=True)
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "offset_u", text="Offset U")
                        col.prop(mod, "offset_v", text="V")

                    # --- Caps ---
                    box, is_open = draw_subpanel(main_col, wm, "array_show_caps", "Caps")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "start_cap", text="Cap Start")
                        col.prop(mod, "end_cap",   text="End")

                # =====================================================================
                # === BEVEL ===
                # =====================================================================
                elif mod.type == 'BEVEL':
                    edge_bevel = mod.affect != 'VERTICES'

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.prop(mod, "affect", expand=True)
                    main_col.separator()

                    col = main_col.column()
                    col.use_property_split = True
                    col.use_property_decorate = False
                    col.prop(mod, "offset_type")
                    if mod.offset_type == 'PERCENT':
                        col.prop(mod, "width_pct")
                    else:
                        col.prop(mod, "width", text="Amount")
                    col.prop(mod, "segments")
                    main_col.separator()

                    col = main_col.column()
                    col.use_property_split = True
                    col.use_property_decorate = False
                    col.prop(mod, "limit_method")
                    if mod.limit_method == 'ANGLE':
                        col.prop(mod, "angle_limit")
                    elif mod.limit_method == 'WEIGHT':
                        prop_name = "edge_weight" if edge_bevel else "vertex_weight"
                        col.prop(mod, prop_name)
                    elif mod.limit_method == 'VGROUP':
                        row = main_col.row(align=True)
                        row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                        row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    # --- Profile ---
                    box, is_open = draw_subpanel(main_col, wm, "bevel_show_profile", "Profile")
                    if is_open:
                        col = box.column()
                        row2 = col.row(align=True)
                        row2.prop(mod, "profile_type", expand=True)

                        col.use_property_split = True
                        col.use_property_decorate = False

                        if mod.profile_type in ('SUPERELLIPSE', 'CUSTOM'):
                            row3 = col.row()
                            if mod.profile_type == 'SUPERELLIPSE':
                                row3.prop(mod, "profile", slider=True, text="Shape")
                            else:
                                sharp_sharp = (mod.miter_inner == 'MITER_SHARP' and mod.miter_outer == 'MITER_SHARP')
                                row3.active = edge_bevel and not sharp_sharp
                                row3.prop(mod, "profile", slider=True, text="Miter Shape")

                            if mod.profile_type == 'CUSTOM':
                                sub = col.column()
                                sub.use_property_decorate = False
                                sub.template_curveprofile(mod, "custom_profile")

                    # --- Geometry ---
                    box, is_open = draw_subpanel(main_col, wm, "bevel_show_geometry", "Geometry")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False

                        row2 = col.row()
                        row2.active = edge_bevel
                        row2.prop(mod, "miter_outer", text="Miter Outer")
                        row2 = col.row()
                        row2.active = edge_bevel
                        row2.prop(mod, "miter_inner", text="Inner")
                        if mod.miter_inner == 'MITER_ARC':
                            row2 = col.row()
                            row2.active = edge_bevel
                            row2.prop(mod, "spread")
                        col.separator()

                        row2 = col.row()
                        row2.active = edge_bevel
                        row2.prop(mod, "vmesh_method", text="Intersections")
                        col.prop(mod, "use_clamp_overlap")
                        row2 = col.row()
                        row2.active = edge_bevel
                        row2.prop(mod, "loop_slide")

                    # --- Shading ---
                    box, is_open = draw_subpanel(main_col, wm, "bevel_show_shading", "Shading")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False

                        col.prop(mod, "harden_normals")

                        col2 = col.column(align=True, heading="Mark")
                        col2.active = edge_bevel
                        col2.prop(mod, "mark_seam", text="Seam")
                        col2.prop(mod, "mark_sharp", text="Sharp")

                        col.prop(mod, "material")
                        col.prop(mod, "face_strength_mode")

                # =====================================================================
                # === BOOLEAN ===
                # =====================================================================
                elif mod.type == 'BOOLEAN':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "operation", expand=True)
                    main_col.separator()

                    main_col.prop(mod, "operand_type", text="Operand Type")
                    if mod.operand_type == 'COLLECTION':
                        main_col.prop(mod, "collection", text="Collection")
                    else:
                        main_col.prop(mod, "object", text="Object")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Solver")
                    split.row(align=True).prop(mod, "solver", expand=True)

                    box, is_open = draw_subpanel(main_col, wm, "boolean_show_solver_options", "Solver Options")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        if mod.solver == 'FAST':
                            col.prop(mod, "double_threshold", text="Overlap Threshold")
                        else:
                            if hasattr(mod, "material_mode"):
                                col.prop(mod, "material_mode", text="Materials")
                            col.prop(mod, "use_self",          text="Self Intersection")
                            col.prop(mod, "use_hole_tolerant", text="Hole Tolerant")

                # =====================================================================
                # === BUILD ===
                # =====================================================================
                elif mod.type == 'BUILD':
                    main_col.prop(mod, "frame_start",    text="Start Frame")
                    main_col.prop(mod, "frame_duration", text="Length")
                    main_col.prop(mod, "use_reverse",    text="Reversed")
                    main_col.separator()

                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    icon = 'TRIA_DOWN' if wm.build_show_randomize else 'RIGHTARROW'
                    row.prop(wm, "build_show_randomize", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_random_order", text="Randomize")
                    if wm.build_show_randomize:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.enabled = mod.use_random_order
                        col.prop(mod, "seed", text="Seed")

                # =====================================================================
                # === DECIMATE ===
                # =====================================================================
                elif mod.type == 'DECIMATE':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "decimate_type", expand=True)
                    main_col.separator()

                    if mod.decimate_type == 'COLLAPSE':
                        main_col.prop(mod, "ratio")

                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Symmetry")
                        right = split.row(align=True)
                        right.prop(mod, "use_symmetry", text="")
                        sub = right.row(align=True)
                        sub.active = mod.use_symmetry
                        sub.prop(mod, "symmetry_axis", expand=True)

                        main_col.prop(mod, "use_collapse_triangulate", text="Triangulate")

                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Vertex Group")
                        right = split.row(align=True)
                        right.prop_search(mod, "vertex_group", obj, "vertex_groups", text="")
                        right.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                        main_col.prop(mod, "vertex_group_factor", text="Factor")

                    elif mod.decimate_type == 'UNSUBDIV':
                        main_col.prop(mod, "iterations")

                    elif mod.decimate_type == 'DISSOLVE':
                        main_col.prop(mod, "angle_limit")
                        main_col.prop(mod, "delimit", expand=True)
                        main_col.separator()
                        main_col.prop(mod, "use_dissolve_boundaries", text="All Boundaries")

                    main_col.separator()
                    if hasattr(mod, "face_count"):
                        main_col.label(text=f"Face Count: {mod.face_count}", icon='MESH_DATA')

                # =====================================================================
                # === EDGE SPLIT ===
                # =====================================================================
                elif mod.type == 'EDGE_SPLIT':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Edge Angle")
                    right = split.row(align=True)
                    right.prop(mod, "use_edge_angle", text="")
                    sub = right.row(align=True)
                    sub.active = mod.use_edge_angle
                    sub.prop(mod, "split_angle", text="")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_edge_sharp", text="Sharp Edges")

                # =====================================================================
                # === MASK ===
                # =====================================================================
                elif mod.type == 'MASK':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "mode", expand=True)
                    main_col.separator()

                    if mod.mode == 'ARMATURE':
                        row = main_col.row(align=True)
                        row.prop(mod, "armature")
                        row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    else:
                        row = main_col.row(align=True)
                        row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                        row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                        main_col.prop(mod, "use_smooth", text="Smooth")

                    main_col.prop(mod, "threshold")

                # =====================================================================
                # === MIRROR ===
                # =====================================================================
                elif mod.type == 'MIRROR':
                    def draw_axis_row(layout, label, prop):
                        row = layout.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text=label)
                        r = split.row(align=True)
                        r.prop(mod, prop, index=0, text="X", toggle=True)
                        r.prop(mod, prop, index=1, text="Y", toggle=True)
                        r.prop(mod, prop, index=2, text="Z", toggle=True)

                    draw_axis_row(main_col, "Axis",   "use_axis")
                    draw_axis_row(main_col, "Bisect", "use_bisect_axis")
                    draw_axis_row(main_col, "Flip",   "use_bisect_flip_axis")
                    main_col.separator()

                    main_col.prop(mod, "mirror_object")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_clip", text="Clipping")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Merge")
                    right = split.row(align=True)
                    right.prop(mod, "use_mirror_merge", text="")
                    sub = right.row(align=True)
                    sub.active = mod.use_mirror_merge
                    sub.prop(mod, "merge_threshold", text="")

                    main_col.prop(mod, "bisect_threshold")
                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "mirror_show_data", "Data")
                    if is_open:
                        col = box.column()
                        col.use_property_split = False

                        row = col.row(align=True)
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Mirror U")
                        right = split.row(align=True)
                        right.prop(mod, "use_mirror_u", text="")
                        sub = right.row(align=True)
                        sub.active = mod.use_mirror_u
                        sub.prop(mod, "mirror_offset_u", text="")

                        row = col.row(align=True)
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="V")
                        right = split.row(align=True)
                        right.prop(mod, "use_mirror_v", text="")
                        sub = right.row(align=True)
                        sub.active = mod.use_mirror_v
                        sub.prop(mod, "mirror_offset_v", text="")

                        col.separator()

                        row = col.row(align=True)
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Offset U")
                        split.prop(mod, "offset_u", text="")

                        row = col.row(align=True)
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="V")
                        split.prop(mod, "offset_v", text="")

                        col.separator()

                        if hasattr(mod, "use_mirror_vertex_groups"):
                            row = col.row(align=True)
                            split = row.split(factor=0.35)
                            split.label(text="")
                            split.prop(mod, "use_mirror_vertex_groups", text="Vertex Groups")

                        if hasattr(mod, "use_mirror_udim"):
                            row = col.row(align=True)
                            split = row.split(factor=0.35)
                            split.label(text="")
                            split.prop(mod, "use_mirror_udim", text="Flip UDIM")

                # =====================================================================
                # === MULTIRES ===
                # =====================================================================
                elif mod.type == 'MULTIRES':
                    main_col.prop(mod, "levels",        text="Levels Viewport")
                    main_col.prop(mod, "sculpt_levels", text="Sculpt")
                    main_col.prop(mod, "render_levels", text="Render")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    sub = split.row(align=True)
                    sub.active = False
                    sub.prop(mod, "use_sculpt_base_mesh", text="Sculpt Base Mesh")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "show_only_control_edges", text="Optimal Display")
                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "multires_show_subdivision", "Subdivision")
                    if is_open:
                        col = box.column(align=True)
                        col.use_property_split = False

                        op = col.operator("object.multires_subdivide", text="Subdivide")
                        op.modifier = mod.name
                        op.mode = 'CATMULL_CLARK'

                        row = col.row(align=True)
                        op = row.operator("object.multires_subdivide", text="Simple")
                        op.modifier = mod.name
                        op.mode = 'SIMPLE'
                        op = row.operator("object.multires_subdivide", text="Linear")
                        op.modifier = mod.name
                        op.mode = 'LINEAR'

                        col.separator()
                        col.operator("object.multires_unsubdivide",           text="Unsubdivide").modifier          = mod.name
                        col.operator("object.multires_higher_levels_delete",  text="Delete Higher").modifier        = mod.name

                    box, is_open = draw_subpanel(main_col, wm, "multires_show_shape", "Shape")
                    if is_open:
                        col = box.column(align=True)
                        col.use_property_split = False
                        row = col.row(align=True)
                        row.operator("object.multires_reshape",    text="Reshape").modifier    = mod.name
                        row.operator("object.multires_base_apply", text="Apply Base").modifier = mod.name

                    box, is_open = draw_subpanel(main_col, wm, "multires_show_generate", "Generate")
                    if is_open:
                        col = box.column(align=True)
                        col.use_property_split = False
                        col.operator("object.multires_rebuild_subdiv", text="Rebuild Subdivisions").modifier = mod.name
                        col.operator("object.multires_external_save",  text="Save External...").modifier     = mod.name

                    box, is_open = draw_subpanel(main_col, wm, "multires_show_advanced", "Advanced")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "quality",         text="Quality")
                        col.prop(mod, "uv_smooth",       text="UV Smooth")
                        col.prop(mod, "boundary_smooth", text="Boundary Smooth")

                        row = col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_creases", text="Use Creases")

                        row = col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_custom_normals", text="Use Custom Normals")

                # =====================================================================
                # === SOLIDIFY ===
                # =====================================================================
                elif mod.type == 'SOLIDIFY':
                    main_col.separator()
                    main_col.prop(mod, "solidify_mode", text="Mode")

                    if mod.solidify_mode == 'NON_MANIFOLD':
                        try: main_col.prop(mod, "nonmanifold_thickness_mode", text="Thickness Mode")
                        except: pass
                        try: main_col.prop(mod, "nonmanifold_boundary_mode",  text="Boundary Shape")
                        except: pass

                    main_col.prop(mod, "thickness")
                    main_col.prop(mod, "offset")

                    if mod.solidify_mode == 'NON_MANIFOLD':
                        try: main_col.prop(mod, "nonmanifold_merge_threshold", text="Merge Threshold")
                        except: pass

                    if mod.solidify_mode == 'EXTRUDE':
                        main_col.prop(mod, "use_even_offset", text="Even Thickness")

                    main_col.prop(mod, "use_rim", text="Fill Rim")
                    if mod.use_rim:
                        main_col.prop(mod, "use_rim_only", text="Only Rim")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                    try: main_col.prop(mod, "thickness_vertex_group", text="Factor")
                    except: pass

                    if mod.solidify_mode == 'NON_MANIFOLD':
                        try: main_col.prop(mod, "use_flat_faces", text="Flat Faces")
                        except: pass

                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "solidify_show_normals", "Normals")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "use_flip_normals",    text="Flip")
                        col.prop(mod, "use_quality_normals", text="High Quality")

                    box, is_open = draw_subpanel(main_col, wm, "solidify_show_materials", "Materials")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "material_offset",     text="Material Offset")
                        col.prop(mod, "material_offset_rim", text="Rim")

                    box, is_open = draw_subpanel(main_col, wm, "solidify_show_edge_data", "Edge Data")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "edge_crease_inner", text="Crease Inner")
                        col.prop(mod, "edge_crease_outer", text="Outer")
                        col.prop(mod, "edge_crease_rim",   text="Rim")
                        try: col.prop(mod, "bevel_convex", text="Bevel Convex")
                        except: pass

                    box, is_open = draw_subpanel(main_col, wm, "solidify_show_clamp", "Thickness Clamp")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "thickness_clamp", text="Clamp")
                        try: col.prop(mod, "use_thickness_angle_clamp", text="Angle Clamp")
                        except: pass

                    box, is_open = draw_subpanel(main_col, wm, "solidify_show_output", "Output Vertex Groups")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop_search(mod, "shell_vertex_group", obj, "vertex_groups", text="Shell Group")
                        col.prop_search(mod, "rim_vertex_group",   obj, "vertex_groups", text="Rim Group")

                # =====================================================================
                # === REMESH ===
                # =====================================================================
                elif mod.type == 'REMESH':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "mode", expand=True)
                    main_col.separator()

                    if mod.mode == 'VOXEL':
                        main_col.prop(mod, "voxel_size",      text="Voxel Size")
                        main_col.prop(mod, "adaptivity",      text="Adaptivity")
                        main_col.prop(mod, "use_smooth_shade", text="Smooth Shading")
                    else:
                        main_col.prop(mod, "octree_depth", text="Octree Depth")
                        main_col.prop(mod, "scale",        text="Scale")

                        if mod.mode == 'SHARP':
                            main_col.prop(mod, "sharpness", text="Sharpness")

                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_remove_disconnected", text="Remove Disconnected")

                        row = main_col.row(align=True)
                        row.use_property_split = False
                        row.active = mod.use_remove_disconnected
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Threshold")
                        split.prop(mod, "threshold", text="")

                        main_col.separator()
                        main_col.prop(mod, "use_smooth_shade", text="Smooth Shading")

                # =====================================================================
                # === SCREW ===
                # =====================================================================
                elif mod.type == 'SCREW':
                    main_col.prop(mod, "angle",        text="Angle")
                    main_col.prop(mod, "screw_offset", text="Screw")
                    main_col.prop(mod, "iterations",   text="Iterations")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Axis")
                    split.row(align=True).prop(mod, "axis", expand=True)

                    main_col.prop(mod, "object", text="Axis Object")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    sub = split.row(align=True)
                    sub.active = mod.object is not None
                    sub.prop(mod, "use_object_screw_offset", text="Object Screw")
                    main_col.separator()

                    main_col.prop(mod, "steps",        text="Steps Viewport")
                    main_col.prop(mod, "render_steps", text="Render")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Merge")
                    right = split.row(align=True)
                    right.prop(mod, "use_merge_vertices", text="")
                    sub = right.row(align=True)
                    sub.active = mod.use_merge_vertices
                    sub.prop(mod, "merge_threshold", text="")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Stretch UVs")
                    right = split.row(align=True)
                    right.prop(mod, "use_stretch_u", text="U", toggle=True)
                    right.prop(mod, "use_stretch_v", text="V", toggle=True)
                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "screw_show_normals", "Normals")
                    if is_open:
                        col = box.column()
                        col.use_property_split = False
                        split = col.row(align=True).split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_smooth_shade",     text="Smooth Shading")
                        split = col.row(align=True).split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_normal_calculate", text="Calculate Order")
                        split = col.row(align=True).split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_normal_flip",      text="Flip")

                # =====================================================================
                # === SKIN ===
                # =====================================================================
                elif mod.type == 'SKIN':
                    main_col.prop(mod, "branch_smoothing", text="Branch Smoothing")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Symmetry")
                    right = split.row(align=True)
                    right.prop(mod, "use_x_symmetry", text="X", toggle=True)
                    right.prop(mod, "use_y_symmetry", text="Y", toggle=True)
                    right.prop(mod, "use_z_symmetry", text="Z", toggle=True)

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_smooth_shade", text="Smooth Shading")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.operator("object.skin_armature_create", text="Create Armature")
                    row.operator("mesh.customdata_skin_add",    text="Add Skin Data")

                    row = main_col.row(align=True)
                    row.operator("object.skin_loose_mark_clear", text="Mark Loose").action  = 'MARK'
                    row.operator("object.skin_loose_mark_clear", text="Clear Loose").action = 'CLEAR'

                    main_col.operator("object.skin_root_mark",     text="Mark Root")
                    main_col.operator("object.skin_radii_equalize", text="Equalize Radii")

                # =====================================================================
                # === SUBDIVISION SURFACE ===
                # =====================================================================
                elif mod.type == 'SUBSURF':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "subdivision_type", expand=True)
                    main_col.separator()

                    main_col.prop(mod, "levels",        text="Levels Viewport")
                    main_col.prop(mod, "render_levels", text="Render")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "show_only_control_edges", text="Optimal Display")
                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "subdivision_show_advanced", "Advanced")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False

                        row = col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_limit_surface", text="Use Limit Surface")

                        sub = col.column()
                        sub.active = mod.use_limit_surface
                        sub.prop(mod, "quality", text="Quality")

                        col.prop(mod, "uv_smooth",       text="UV Smooth")
                        col.prop(mod, "boundary_smooth", text="Boundary Smooth")

                        row = col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_creases", text="Use Creases")

                        row = col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_custom_normals", text="Use Custom Normals")

                # =====================================================================
                # === TRIANGULATE ===
                # =====================================================================
                elif mod.type == 'TRIANGULATE':
                    main_col.prop(mod, "quad_method",      text="Quad Method")
                    main_col.prop(mod, "ngon_method",      text="N-gon Method")
                    main_col.prop(mod, "min_vertices",     text="Minimum Vertices")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "keep_custom_normals", text="Keep Normals")

                # =====================================================================
                # === VOLUME TO MESH ===
                # =====================================================================
                elif mod.type == 'VOLUME_TO_MESH':
                    main_col.prop(mod, "object",          text="Object")
                    main_col.prop(mod, "grid_name",       text="Grid Name")
                    main_col.prop(mod, "resolution_mode", text="Resolution Mode")

                    if mod.resolution_mode == 'VOXEL_AMOUNT':
                        main_col.prop(mod, "voxel_amount", text="Voxel Amount")
                    elif mod.resolution_mode == 'VOXEL_SIZE':
                        main_col.prop(mod, "voxel_size",   text="Voxel Size")

                    main_col.prop(mod, "threshold",  text="Threshold")
                    main_col.prop(mod, "adaptivity", text="Adaptivity")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_smooth_shade", text="Smooth Shading")

                # =====================================================================
                # === WELD ===
                # =====================================================================
                elif mod.type == 'WELD':
                    main_col.prop(mod, "mode",            text="Mode")
                    main_col.prop(mod, "merge_threshold", text="Distance")

                    if mod.mode == 'CONNECTED':
                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "loose_edges", text="Only Loose Edges")

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", context.active_object, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === WIREFRAME ===
                # =====================================================================
                elif mod.type == 'WIREFRAME':
                    main_col.prop(mod, "thickness", text="Thickness")
                    main_col.prop(mod, "offset",    text="Offset")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_boundary", text="Boundary")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_replace", text="Replace Original")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Thickness")
                    right = split.row(align=True)
                    right.prop(mod, "use_even_offset", text="Even")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_relative_offset", text="Relative")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Crease Edges")
                    right = split.row(align=True)
                    right.prop(mod, "use_crease",    text="")
                    right.prop(mod, "crease_weight", text="")

                    main_col.prop(mod, "material_offset", text="Material Offset")
                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "wireframe_show_vertex_group", "Vertex Group")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        row = col.row(align=True)
                        row.prop_search(mod, "vertex_group", context.active_object, "vertex_groups", text="Vertex Group")
                        row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                        sub = col.row(align=True)
                        sub.active = mod.vertex_group != ""
                        sub.prop(mod, "thickness_vertex_group", text="Factor")

                # =====================================================================
                # === ARMATURE ===
                # =====================================================================
                elif mod.type == 'ARMATURE':
                    main_col.prop(mod, "object", text="Object")

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_deform_preserve_volume", text="Preserve Volume")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_multi_modifier", text="Multi Modifier")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Bind To")
                    right = split.column(align=True)
                    right.prop(mod, "use_vertex_groups",  text="Vertex Groups")
                    right.prop(mod, "use_bone_envelopes", text="Bone Envelopes")

                # =====================================================================
                # === CAST ===
                # =====================================================================
                elif mod.type == 'CAST':
                    main_col.prop(mod, "cast_type", text="Shape")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.4)
                    split.alignment = 'RIGHT'
                    split.label(text="Axis")
                    right = split.row(align=True)
                    right.prop(mod, "use_x", text="X", toggle=True)
                    right.prop(mod, "use_y", text="Y", toggle=True)
                    right.prop(mod, "use_z", text="Z", toggle=True)

                    main_col.prop(mod, "factor",             text="Factor")
                    main_col.prop(mod, "radius",             text="Radius")
                    main_col.prop(mod, "size",               text="Size")
                    main_col.prop(mod, "use_radius_as_size", text="Size from Radius")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                    main_col.prop(mod, "object", text="Object")

                # =====================================================================
                # === CURVE ===
                # =====================================================================
                elif mod.type == 'CURVE':
                    main_col.prop(mod, "object",      text="Curve Object")
                    main_col.prop(mod, "deform_axis", text="Deform Axis")

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === DISPLACE ===
                # =====================================================================
                elif mod.type == 'DISPLACE':
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    if mod.texture:
                        row.template_ID(mod, "texture", new="texture.new")
                    else:
                        row.template_ID(mod, "texture")
                        op = row.operator("object.displace_new_texture", text="New", icon='ADD')
                        op.modifier_name = mod.name

                    main_col.prop(mod, "texture_coords", text="Coordinates")
                    main_col.prop(mod, "direction",      text="Direction")
                    main_col.separator()
                    main_col.prop(mod, "strength",       text="Strength")
                    main_col.prop(mod, "mid_level",      text="Midlevel")

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === DATA TRANSFER ===
                # =====================================================================
                elif mod.type == 'DATA_TRANSFER':
                    row = main_col.row(align=True)
                    row.prop(mod, "object", text="Source")
                    row.prop(mod, "use_object_transform", text="", icon='ORIENTATION_GLOBAL')
                    main_col.separator()
                    main_col.prop(mod, "mix_mode",   text="Mix Mode")
                    main_col.prop(mod, "mix_factor", text="Mix Factor")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    op_row = main_col.row()
                    op_row.operator_context = 'EXEC_DEFAULT'
                    op_row.operator("object.datalayout_transfer", text="Generate Data Layers")
                    main_col.separator()

                    # Vertex Data
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    is_open = wm.data_transfer_show_vertex
                    icon = 'TRIA_DOWN' if is_open else 'RIGHTARROW'
                    row.prop(wm, "data_transfer_show_vertex", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_vert_data", text="Vertex Data")
                    if is_open:
                        col = box.column()
                        col.use_property_split = False
                        col.enabled = mod.use_vert_data
                        # Toggle buttons for data types
                        row = col.row(align=True)
                        row.prop(mod, "data_types_verts", expand=True)
                        col2 = box.column()
                        col2.use_property_split = True
                        col2.use_property_decorate = False
                        col2.enabled = mod.use_vert_data
                        col2.prop(mod, "vert_mapping", text="Mapping")

                        # Sub-sections per data type — always visible, collapsible, greyed out until enabled
                        vgroup_active = 'VGROUP_WEIGHTS' in mod.data_types_verts
                        box2, is_open2 = draw_subpanel(box.column(), wm, "data_transfer_show_vgroups", "Vertex Groups")
                        if is_open2:
                            col3 = box2.column()
                            col3.use_property_split = True
                            col3.use_property_decorate = False
                            col3.enabled = vgroup_active
                            col3.prop(mod, "layers_vgroup_select_src", text="Layer Select")
                            col3.prop(mod, "layers_vgroup_select_dst", text="Layer Mapping")

                        color_active = any(t in mod.data_types_verts for t in ('COLOR_VERTEX', 'VCOL'))
                        box2, is_open2 = draw_subpanel(box.column(), wm, "data_transfer_show_vcolors", "Colors")
                        if is_open2:
                            col3 = box2.column()
                            col3.use_property_split = True
                            col3.use_property_decorate = False
                            col3.enabled = color_active
                            col3.prop(mod, "layers_vcol_vert_select_src", text="Layer Select")
                            col3.prop(mod, "layers_vcol_vert_select_dst", text="Layer Mapping")

                    # Edge Data
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    is_open = wm.data_transfer_show_edge
                    icon = 'TRIA_DOWN' if is_open else 'RIGHTARROW'
                    row.prop(wm, "data_transfer_show_edge", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_edge_data", text="Edge Data")
                    if is_open:
                        col = box.column()
                        col.use_property_split = False
                        col.enabled = mod.use_edge_data
                        row2 = col.row(align=True)
                        row2.prop(mod, "data_types_edges", expand=True)
                        col2 = box.column()
                        col2.use_property_split = True
                        col2.use_property_decorate = False
                        col2.enabled = mod.use_edge_data
                        col2.prop(mod, "edge_mapping", text="Edge Mapping")

                    # Face Corner Data
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    is_open = wm.data_transfer_show_face_corner
                    icon = 'TRIA_DOWN' if is_open else 'RIGHTARROW'
                    row.prop(wm, "data_transfer_show_face_corner", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_loop_data", text="Face Corner Data")
                    if is_open:
                        col = box.column()
                        col.use_property_split = False
                        col.enabled = mod.use_loop_data
                        row2 = col.row(align=True)
                        row2.prop(mod, "data_types_loops", expand=True)
                        col2 = box.column()
                        col2.use_property_split = True
                        col2.use_property_decorate = False
                        col2.enabled = mod.use_loop_data
                        col2.prop(mod, "loop_mapping", text="Face Corner Mapping")

                        # Colors sub-section — always visible, collapsible, greyed until enabled
                        loop_color_active = any(t in mod.data_types_loops for t in ('COLOR_CORNER', 'VCOL'))
                        box2, is_open2 = draw_subpanel(box.column(), wm, "data_transfer_show_loop_colors", "Colors")
                        if is_open2:
                            col3 = box2.column()
                            col3.use_property_split = True
                            col3.use_property_decorate = False
                            col3.enabled = loop_color_active
                            col3.prop(mod, "layers_vcol_loop_select_src", text="Layer Select")
                            col3.prop(mod, "layers_vcol_loop_select_dst", text="Layer Mapping")

                        # UVs sub-section — always visible, collapsible, greyed until enabled
                        loop_uv_active = 'UV' in mod.data_types_loops
                        box2, is_open2 = draw_subpanel(box.column(), wm, "data_transfer_show_loop_uvs", "UVs")
                        if is_open2:
                            col3 = box2.column()
                            col3.use_property_split = True
                            col3.use_property_decorate = False
                            col3.enabled = loop_uv_active
                            col3.prop(mod, "layers_uv_select_src", text="Layer Select")
                            col3.prop(mod, "layers_uv_select_dst", text="Layer Mapping")
                            col3.prop(mod, "islands_precision", text="Islands Precision")

                    # Face Data
                    box = main_col.box()
                    row = box.row(align=True)
                    row.use_property_split = False
                    is_open = wm.data_transfer_show_face
                    icon = 'TRIA_DOWN' if is_open else 'RIGHTARROW'
                    row.prop(wm, "data_transfer_show_face", text="", icon=icon, emboss=False)
                    row.prop(mod, "use_poly_data", text="Face Data")
                    if is_open:
                        col = box.column()
                        col.use_property_split = False
                        col.enabled = mod.use_poly_data
                        row2 = col.row(align=True)
                        row2.prop(mod, "data_types_polys", expand=True)
                        col2 = box.column()
                        col2.use_property_split = True
                        col2.use_property_decorate = False
                        col2.enabled = mod.use_poly_data
                        col2.prop(mod, "poly_mapping", text="Face Mapping")

                    # Topology Mapping
                    box, is_open = draw_subpanel(main_col, wm, "data_transfer_show_topology", "Topology Mapping")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        split1 = col.split(factor=0.4, align=True)
                        split1.label(text="Max Distance")
                        sub = split1.row(align=True)
                        sub.prop(mod, "use_max_distance", text="")
                        subsub = sub.row()
                        subsub.active = mod.use_max_distance
                        subsub.prop(mod, "max_distance", text="")

                        split2 = col.split(factor=0.4, align=True)
                        split2.label(text="Ray Radius")
                        split2.prop(mod, "ray_radius", text="")

                # =====================================================================
                # === MESH CACHE ===
                # =====================================================================
                elif mod.type == 'MESH_CACHE':
                    main_col.separator()

                    col = main_col.column()
                    col.use_property_split = True
                    col.use_property_decorate = False
                    col.prop(mod, "cache_format", text="Cache Format")
                    col.prop(mod, "filepath", text="File Path")
                    col.separator()
                    col.prop(mod, "factor", slider=True, text="Factor")
                    col.prop(mod, "deform_mode", text="Deform Mode")
                    col.prop(mod, "interpolation", text="Interpolation")

                    main_col.separator()
                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    # --- Time Remapping ---
                    box, is_open = draw_subpanel(main_col, wm, "mesh_cache_show_time", "Time Remapping")
                    if is_open:
                        col = box.column()
                        row2 = col.row(align=True)
                        row2.prop(mod, "time_mode", expand=True)

                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "play_mode", expand=True)

                        if mod.play_mode == 'SCENE':
                            col.prop(mod, "frame_start", text="Frame Start")
                            col.prop(mod, "frame_scale", text="Frame Scale")
                        else:
                            if mod.time_mode == 'FRAME':
                                col.prop(mod, "eval_frame", text="Evaluation Frame")
                            elif mod.time_mode == 'SECONDS':
                                col.prop(mod, "eval_time", text="Evaluation Time")
                            else:
                                col.prop(mod, "eval_factor", text="Evaluation Factor")

                    # --- Axis Mapping ---
                    box, is_open = draw_subpanel(main_col, wm, "mesh_cache_show_axis", "Axis Mapping")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False

                        axis_col = col.column(align=True)
                        if mod.forward_axis == mod.up_axis:
                            axis_col.alert = True
                        axis_col.prop(mod, "forward_axis", text="Forward Axis")
                        axis_col.prop(mod, "up_axis", text="Up Axis")

                        flip_row = col.row(align=True)
                        flip_row.label(text="Flip Axis")
                        flip_row.prop(mod, "flip_axis", index=0, text="X", toggle=True)
                        flip_row.prop(mod, "flip_axis", index=1, text="Y", toggle=True)
                        flip_row.prop(mod, "flip_axis", index=2, text="Z", toggle=True)

                # =====================================================================
                # === SMOOTH BY ANGLE ===
                # =====================================================================
                elif mod.type == 'NODES':
                    main_col.separator()

                    if mod.node_group is None:
                        main_col.label(text="No node group assigned", icon='ERROR')
                    else:
                        # Read whichever inputs THIS node group actually exposes,
                        # instead of hardcoding one specific node group's socket identifiers.
                        # This makes the panel work automatically for any Geometry Nodes
                        # setup — the user's own, or ones made by other addon authors.
                        col = main_col.column()
                        col.use_property_split = True
                        col.use_property_decorate = False

                        for item in mod.node_group.interface.items_tree:
                            if item.item_type != 'SOCKET':
                                continue  # Sub-panels inside the node group: flat list for now
                            if item.in_out != 'INPUT':
                                continue
                            if getattr(item, "hide_in_modifier", False):
                                continue
                            if item.socket_type == 'NodeSocketGeometry':
                                continue  # Geometry input isn't an editable widget

                            identifier = item.identifier
                            try:
                                col.prop(mod, f'["{identifier}"]', text=item.name)
                            except TypeError:
                                col.label(text=f"{item.name} (unsupported input type)")

                    main_col.separator()

                    # Manage collapsible — generic to every Geometry Nodes modifier
                    box, is_open = draw_subpanel(main_col, wm, "nodes_show_manage", "Manage")
                    if is_open:
                        # Bake sub-section
                        box2, is_open2 = draw_subpanel(box.column(), wm, "nodes_show_bake", "Bake")
                        if is_open2:
                            col = box2.column()
                            col.use_property_split = True
                            col.use_property_decorate = False
                            col.prop(mod, "bake_target",    text="Bake Target")
                            col.prop(mod, "bake_directory", text="Bake Path")

                        # Named Attributes sub-section
                        box3, is_open3 = draw_subpanel(box.column(), wm, "nodes_show_named_attrs", "Named Attributes")
                        if is_open3:
                            col = box3.column()
                            col.label(text="No named attributes used", icon='INFO')

                # =====================================================================
                # === WEIGHTED NORMAL ===
                # =====================================================================
                elif mod.type == 'WEIGHTED_NORMAL':
                    main_col.prop(mod, "mode",   text="Weighting Mode")
                    main_col.prop(mod, "weight", text="Weight")
                    main_col.prop(mod, "thresh", text="Threshold")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "keep_sharp", text="Keep Sharp")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_face_influence", text="Face Influence")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === NORMAL EDIT ===
                # =====================================================================
                elif mod.type == 'NORMAL_EDIT':
                    # Mode toggle buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "mode", expand=True)
                    main_col.separator()

                    main_col.prop(mod, "target", text="Target")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    sub = split.row(align=True)
                    sub.active = mod.mode == 'DIRECTIONAL'
                    sub.prop(mod, "use_direction_parallel", text="Parallel Normals")
                    main_col.separator()

                    # Mix collapsible
                    box, is_open = draw_subpanel(main_col, wm, "normaledit_show_mix", "Mix")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "mix_mode",   text="Mix Mode")
                        col.prop(mod, "mix_factor", text="Mix Factor")
                        col.separator()
                        row = col.row(align=True)
                        row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                        row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                        row = col.row(align=True)
                        row.prop(mod, "mix_limit", text="Max Angle")
                        row.prop(mod, "no_polynors_fix", text="", icon='LOCKED' if mod.no_polynors_fix else 'UNLOCKED')

                    # Offset collapsible — greyed out in Directional mode
                    box, is_open = draw_subpanel(main_col, wm, "normaledit_show_offset", "Offset")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.enabled = mod.mode == 'RADIAL'
                        col.prop(mod, "offset", text="Offset X", index=0)
                        col.prop(mod, "offset", text="Y",        index=1)
                        col.prop(mod, "offset", text="Z",        index=2)

                # =====================================================================
                # === WAVE ===
                # =====================================================================
                elif mod.type == 'WAVE':
                    # Motion X Y toggle buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Motion")
                    right = split.row(align=True)
                    right.prop(mod, "use_x", text="X", toggle=True)
                    right.prop(mod, "use_y", text="Y", toggle=True)

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_cyclic", text="Cyclic")
                    main_col.separator()

                    # Along Normals with X Y Z buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Along Normals")
                    right = split.row(align=True)
                    right.prop(mod, "use_normal", text="")
                    sub = right.row(align=True)
                    sub.active = mod.use_normal
                    sub.prop(mod, "use_normal_x", text="X", toggle=True)
                    sub.prop(mod, "use_normal_y", text="Y", toggle=True)
                    sub.prop(mod, "use_normal_z", text="Z", toggle=True)
                    main_col.separator()

                    main_col.prop(mod, "falloff_radius", text="Falloff")
                    main_col.prop(mod, "height",         text="Height")
                    main_col.prop(mod, "width",          text="Width")
                    main_col.prop(mod, "narrowness",     text="Narrowness")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    # Start Position collapsible
                    box, is_open = draw_subpanel(main_col, wm, "wave_show_start_position", "Start Position")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "start_position_object", text="Object")
                        col.prop(mod, "start_position_x",      text="Start Position X")
                        col.prop(mod, "start_position_y",      text="Y")

                    # Time collapsible
                    box, is_open = draw_subpanel(main_col, wm, "wave_show_time", "Time")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "time_offset",   text="Offset")
                        col.prop(mod, "lifetime",      text="Life")
                        col.prop(mod, "damping_time",  text="Damping")
                        col.prop(mod, "speed",         text="Speed")

                    # Texture collapsible
                    box, is_open = draw_subpanel(main_col, wm, "wave_show_texture", "Texture")
                    if is_open:
                        row = box.row(align=True)
                        row.use_property_split = False
                        if mod.texture:
                            row.template_ID(mod, "texture", new="texture.new")
                        else:
                            row.template_ID(mod, "texture")
                            op = row.operator("object.displace_new_texture", text="New", icon='ADD')
                            op.modifier_name = mod.name
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "texture_coords", text="Coordinates")
                        if mod.texture_coords == 'OBJECT':
                            col.prop(mod, "texture_coords_object", text="Object")
                        elif mod.texture_coords == 'UV':
                            col.prop_search(mod, "uv_layer", obj.data, "uv_layers", text="UV Map")

                # =====================================================================
                # === WARP ===
                # =====================================================================
                elif mod.type == 'WARP':
                    main_col.prop(mod, "object_from", text="Object From")
                    main_col.prop(mod, "object_to",   text="Object To")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_volume_preserve", text="Preserve Volume")
                    main_col.separator()

                    main_col.prop(mod, "strength", text="Strength")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    # Falloff collapsible
                    box, is_open = draw_subpanel(main_col, wm, "warp_show_falloff", "Falloff")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "falloff_type", text="Type")
                        col.prop(mod, "falloff_radius", text="Radius")
                        if mod.falloff_type == 'CURVE':
                            col.template_curve_mapping(mod, "falloff_curve")

                    # Texture collapsible
                    box, is_open = draw_subpanel(main_col, wm, "warp_show_texture", "Texture")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        row = box.row(align=True)
                        row.use_property_split = False
                        if mod.texture:
                            row.template_ID(mod, "texture", new="texture.new")
                        else:
                            row.template_ID(mod, "texture")
                            op = row.operator("object.warp_new_texture", text="New", icon='ADD')
                            op.modifier_name = mod.name
                        col.prop(mod, "texture_coords",  text="Coordinates")
                        if mod.texture_coords == 'OBJECT':
                            col.prop(mod, "texture_coords_object", text="Object")
                        elif mod.texture_coords == 'UV':
                            col.prop_search(mod, "uv_layer", obj.data, "uv_layers", text="UV Map")

                # =====================================================================
                # === SURFACE DEFORM ===
                # =====================================================================
                elif mod.type == 'SURFACE_DEFORM':
                    main_col.prop(mod, "target",               text="Target")
                    main_col.prop(mod, "falloff",              text="Interpolation Falloff")
                    main_col.prop(mod, "strength",             text="Strength")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_sparse_bind", text="Sparse Bind")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.enabled = mod.target is not None
                    if mod.is_bound:
                        row.operator("object.surfacedeform_bind", text="Unbind").modifier = mod.name
                    else:
                        row.operator("object.surfacedeform_bind", text="Bind").modifier = mod.name

                # =====================================================================
                # === LAPLACIAN SMOOTH ===
                # =====================================================================
                elif mod.type == 'LAPLACIANSMOOTH':
                    main_col.prop(mod, "iterations", text="Repeat")
                    main_col.separator()

                    # Axis X Y Z toggle buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Axis")
                    right = split.row(align=True)
                    right.prop(mod, "use_x", text="X", toggle=True)
                    right.prop(mod, "use_y", text="Y", toggle=True)
                    right.prop(mod, "use_z", text="Z", toggle=True)
                    main_col.separator()

                    main_col.prop(mod, "lambda_factor", text="Lambda Factor")
                    main_col.prop(mod, "lambda_border", text="Lambda Border")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_volume_preserve", text="Preserve Volume")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_normalized", text="Normalized")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === CORRECTIVE SMOOTH ===
                # =====================================================================
                elif mod.type == 'CORRECTIVE_SMOOTH':
                    main_col.prop(mod, "factor",      text="Factor")
                    main_col.prop(mod, "iterations",  text="Repeat")
                    main_col.prop(mod, "scale",       text="Scale")
                    main_col.prop(mod, "smooth_type", text="Smooth Type")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_only_smooth", text="Only Smooth")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_pin_boundary", text="Pin Boundaries")
                    main_col.separator()

                    main_col.prop(mod, "rest_source", text="Rest Source")
                    if mod.rest_source == 'BIND':
                        main_col.operator("object.correctivesmooth_bind", text="Unbind" if mod.is_bind else "Bind").modifier = mod.name

                # =====================================================================
                # === SMOOTH ===
                # =====================================================================
                elif mod.type == 'SMOOTH':
                    # Axis X Y Z toggle buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Axis")
                    right = split.row(align=True)
                    right.prop(mod, "use_x", text="X", toggle=True)
                    right.prop(mod, "use_y", text="Y", toggle=True)
                    right.prop(mod, "use_z", text="Z", toggle=True)
                    main_col.separator()

                    main_col.prop(mod, "factor", text="Factor")
                    main_col.prop(mod, "iterations", text="Repeat")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === SIMPLE DEFORM ===
                # =====================================================================
                elif mod.type == 'SIMPLE_DEFORM':
                    # Mode toggle buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    row.alignment = 'CENTER'
                    row.prop(mod, "deform_method", expand=True)
                    main_col.separator()

                    if mod.deform_method in {'TWIST', 'BEND'}:
                        main_col.prop(mod, "angle", text="Angle")
                    else:
                        main_col.prop(mod, "factor", text="Factor")

                    main_col.prop(mod, "origin", text="Origin")

                    # Axis X Y Z toggle buttons
                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.alignment = 'RIGHT'
                    split.label(text="Axis")
                    split.row(align=True).prop(mod, "deform_axis", expand=True)
                    main_col.separator()

                    # Restrictions collapsible
                    box, is_open = draw_subpanel(main_col, wm, "simple_deform_show_restrictions", "Restrictions")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "limits", text="Limits")

                        # Lock Y Z toggle buttons — not shown for Bend
                        if mod.deform_method != 'BEND':
                            row = col.row(align=True)
                            row.use_property_split = False
                            split = row.split(factor=0.35)
                            split.alignment = 'RIGHT'
                            split.label(text="Lock")
                            right = split.row(align=True)
                            right.prop(mod, "lock_y", text="Y", toggle=True)
                            right.prop(mod, "lock_z", text="Z", toggle=True)

                        col.separator()
                        row = box.row(align=True)
                        row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                        row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === SHRINKWRAP ===
                # =====================================================================
                elif mod.type == 'SHRINKWRAP':
                    main_col.prop(mod, "wrap_method", text="Wrap Method")
                    main_col.separator()
                    if mod.wrap_method != 'NEAREST_VERTEX':
                        main_col.prop(mod, "wrap_mode", text="Snap Mode")
                        main_col.separator()

                    if mod.wrap_method == 'PROJECT':
                        main_col.separator()
                        main_col.prop(mod, "project_limit",  text="Limit")
                        main_col.prop(mod, "subsurf_levels", text="Subdivision Levels")
                        main_col.separator()

                        # Axis X Y Z toggle buttons
                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Axis")
                        right = split.row(align=True)
                        right.prop(mod, "use_project_x", text="X", toggle=True)
                        right.prop(mod, "use_project_y", text="Y", toggle=True)
                        right.prop(mod, "use_project_z", text="Z", toggle=True)
                        main_col.separator()

                        # Negative / Positive
                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_negative_direction", text="Negative")

                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_positive_direction", text="Positive")
                        main_col.separator()

                        # Face Cull toggle buttons
                        row = main_col.row(align=True)
                        row.use_property_split = False
                        split = row.split(factor=0.35)
                        split.alignment = 'RIGHT'
                        split.label(text="Face Cull")
                        split.row(align=True).prop(mod, "cull_face", expand=True)

                        # Invert Cull — greyed out when Face Cull is Off
                        row = main_col.row(align=True)
                        row.use_property_split = False
                        row.active = mod.cull_face != 'OFF'
                        split = row.split(factor=0.35)
                        split.label(text="")
                        split.prop(mod, "use_invert_cull", text="Invert Cull")

                    main_col.separator()
                    main_col.prop(mod, "target", text="Target")
                    if mod.wrap_method == 'PROJECT':
                        main_col.prop(mod, "auxiliary_target", text="Auxiliary Target")
                    main_col.separator()
                    main_col.prop(mod, "offset", text="Offset")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')

                # =====================================================================
                # === MESH DEFORM ===
                # =====================================================================
                elif mod.type == 'MESH_DEFORM':
                    main_col.prop(mod, "object", text="Object")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    main_col.prop(mod, "precision", text="Precision")

                    row = main_col.row(align=True)
                    row.use_property_split = False
                    split = row.split(factor=0.35)
                    split.label(text="")
                    split.prop(mod, "use_dynamic_bind", text="Dynamic")
                    main_col.separator()

                    if mod.is_bound:
                        main_col.operator("object.meshdeform_bind", text="Unbind").modifier = mod.name
                    else:
                        main_col.operator("object.meshdeform_bind", text="Bind").modifier = mod.name

                # =====================================================================
                # === LATTICE ===
                # =====================================================================
                elif mod.type == 'LATTICE':
                    main_col.prop(mod, "object", text="Object")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    main_col.prop(mod, "strength", text="Strength")

                # =====================================================================
                # === LAPLACIAN DEFORM ===
                # =====================================================================
                elif mod.type == 'LAPLACIANDEFORM':
                    main_col.prop(mod, "iterations", text="Repeat")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Anchor Weights")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.enabled = mod.vertex_group != ""
                    if mod.is_bind:
                        row.operator("object.laplaciandeform_bind", text="Unbind").modifier = mod.name
                    else:
                        row.operator("object.laplaciandeform_bind", text="Bind").modifier = mod.name

                # =====================================================================
                # === HOOK ===
                # =====================================================================
                elif mod.type == 'HOOK':
                    main_col.prop(mod, "object", text="Object")
                    if mod.object and mod.object.type == 'ARMATURE':
                        main_col.prop_search(mod, "subtarget", mod.object.data, "bones", text="Bone")
                    main_col.separator()

                    row = main_col.row(align=True)
                    row.prop_search(mod, "vertex_group", obj, "vertex_groups", text="Vertex Group")
                    row.prop(mod, "invert_vertex_group", text="", icon='ARROW_LEFTRIGHT')
                    main_col.separator()

                    main_col.prop(mod, "strength", text="Strength")
                    main_col.separator()

                    box, is_open = draw_subpanel(main_col, wm, "hook_show_falloff", "Falloff")
                    if is_open:
                        col = box.column()
                        col.use_property_split = True
                        col.use_property_decorate = False
                        col.prop(mod, "falloff_type", text="Type")
                        col.prop(mod, "falloff_radius", text="Radius")
                        col.prop(mod, "use_falloff_uniform", text="Uniform Falloff")
                        if mod.falloff_type == 'CURVE':
                            col.template_curve_mapping(mod, "falloff_curve")

                # =====================================================================
                # === FALLBACK ===
                # =====================================================================
                else:
                    if hasattr(mod, "bl_rna"):
                        for prop in mod.bl_rna.properties:
                            if not prop.is_readonly and prop.identifier not in {
                                "name", "type", "show_viewport", "show_render",
                                "show_in_editmode", "show_on_cage", "show_expanded"
                            }:
                                try: main_col.prop(mod, prop.identifier)
                                except: pass

    def execute(self, context):
        return {'FINISHED'}

    def cancel(self, context):
        pass


# --- Registration ---
def register():
    bpy.utils.register_class(MasterModifierProps)
    bpy.utils.register_class(OBJECT_OT_displace_new_texture)
    bpy.utils.register_class(OBJECT_OT_warp_new_texture)
    bpy.utils.register_class(OBJECT_OT_modifier_action_v80)
    bpy.utils.register_class(OBJECT_OT_modifier_menu_v80)
    bpy.utils.register_class(OBJECT_OT_master_modifier_popup_v80)
    bpy.types.WindowManager.master_modifier_props = bpy.props.PointerProperty(type=MasterModifierProps)

    wm = bpy.context.window_manager
    if wm.keyconfigs.addon:
        km = wm.keyconfigs.addon.keymaps.new(name='3D View', space_type='VIEW_3D')
        km.keymap_items.new(
            OBJECT_OT_master_modifier_popup_v80.bl_idname,
            type='SPACE', value='PRESS', alt=True
        )

def unregister():
    bpy.utils.unregister_class(MasterModifierProps)
    bpy.utils.unregister_class(OBJECT_OT_displace_new_texture)
    bpy.utils.unregister_class(OBJECT_OT_warp_new_texture)
    bpy.utils.unregister_class(OBJECT_OT_modifier_action_v80)
    bpy.utils.unregister_class(OBJECT_OT_modifier_menu_v80)
    bpy.utils.unregister_class(OBJECT_OT_master_modifier_popup_v80)
    del bpy.types.WindowManager.master_modifier_props

if __name__ == "__main__":
    try:
        unregister()
    except:
        pass
    register()

print("MASTER MODIFIER: Script loaded successfully!")