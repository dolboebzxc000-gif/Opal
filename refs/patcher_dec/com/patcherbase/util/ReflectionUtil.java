/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 */
package com.patcherbase.util;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;

@Hi
public class ReflectionUtil {
    public static native Object invokeMethod(Object var0, String var1, Object ... var2);

    public static native Object invokeStaticMethod(Class<?> var0, String var1, Object ... var2);

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        ReflectionUtil.$jnicLoader();
    }
}

