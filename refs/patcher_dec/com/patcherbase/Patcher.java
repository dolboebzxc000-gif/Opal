/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 */
package com.patcherbase;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;
import java.lang.instrument.Instrumentation;

@Hi
public class Patcher {
    public static native void premain(String var0, Instrumentation var1) throws Exception;

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        Patcher.$jnicLoader();
    }
}

