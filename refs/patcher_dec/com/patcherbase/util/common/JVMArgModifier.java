/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 */
package com.patcherbase.util.common;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;
import java.util.List;

@Hi
public class JVMArgModifier {
    private static List<String> vmArgs;

    public static native List<String> getVmArgs();

    public static native void removeArgs(String ... var0);

    public static native void addArgs(String ... var0);

    public static native void clearArgs();

    static native /* synthetic */ void $jnicClinit();

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        JVMArgModifier.$jnicLoader();
        JVMArgModifier.$jnicClinit();
    }
}

