/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 *  org.objectweb.asm.tree.AbstractInsnNode
 *  org.objectweb.asm.tree.InsnList
 *  org.objectweb.asm.tree.MethodNode
 */
package com.patcherbase.util;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import org.objectweb.asm.tree.AbstractInsnNode;
import org.objectweb.asm.tree.InsnList;
import org.objectweb.asm.tree.MethodNode;

@Hi
public class InstructionModifier {
    private static final InsnList EMPTY_LIST;
    private final Map<AbstractInsnNode, InsnList> replacements = new HashMap<AbstractInsnNode, InsnList>();
    private final Map<AbstractInsnNode, InsnList> appends = new HashMap<AbstractInsnNode, InsnList>();
    private final Map<AbstractInsnNode, InsnList> prepends = new HashMap<AbstractInsnNode, InsnList>();

    public native void append(AbstractInsnNode var1, InsnList var2);

    public native void prepend(AbstractInsnNode var1, InsnList var2);

    public native void replace(AbstractInsnNode var1, AbstractInsnNode ... var2);

    public native void replace(AbstractInsnNode var1, InsnList var2);

    public native void remove(AbstractInsnNode var1);

    public native void removeAll(List<AbstractInsnNode> var1);

    public native void apply(MethodNode var1);

    private static native /* synthetic */ void lambda$apply$2(MethodNode var0, AbstractInsnNode var1, InsnList var2);

    private static native /* synthetic */ void lambda$apply$1(MethodNode var0, AbstractInsnNode var1, InsnList var2);

    private static native /* synthetic */ void lambda$apply$0(MethodNode var0, AbstractInsnNode var1, InsnList var2);

    static native /* synthetic */ void $jnicClinit();

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        InstructionModifier.$jnicLoader();
        InstructionModifier.$jnicClinit();
    }
}

