/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 *  org.objectweb.asm.tree.AbstractInsnNode
 *  org.objectweb.asm.tree.InsnList
 */
package com.patcherbase.util;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;
import org.objectweb.asm.tree.AbstractInsnNode;
import org.objectweb.asm.tree.InsnList;

@Hi
public class InsnListUtil {
    public static native InsnList of(AbstractInsnNode ... var0);

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        InsnListUtil.$jnicLoader();
    }
}

