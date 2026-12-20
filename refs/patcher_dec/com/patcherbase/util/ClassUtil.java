/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 *  org.objectweb.asm.tree.ClassNode
 */
package com.patcherbase.util;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;
import org.objectweb.asm.tree.ClassNode;

@Hi
public class ClassUtil {
    public static native ClassNode toClassNode(byte[] var0);

    public static native ClassNode toClassNodeByClass(Class<?> var0);

    public static native ClassNode toClassNodeByClassName(String var0);

    public static native byte[] toBytes(ClassNode var0);

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        ClassUtil.$jnicLoader();
    }
}

