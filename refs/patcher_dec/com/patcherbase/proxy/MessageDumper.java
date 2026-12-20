/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  com.google.gson.JsonObject
 *  dev.jnic.LHGrkd.JNICLoader
 */
package com.patcherbase.proxy;

import com.google.gson.JsonObject;
import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;

@Hi
public class MessageDumper {
    private static final JsonObject messages;

    public static native void dumpMessage(String var0, String var1);

    static native /* synthetic */ void $jnicClinit();

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        MessageDumper.$jnicLoader();
        MessageDumper.$jnicClinit();
    }
}

