/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  dev.jnic.LHGrkd.JNICLoader
 *  org.objectweb.asm.Opcodes
 */
package com.patcherbase.transformer;

import com.patcherbase.Hi;
import dev.jnic.LHGrkd.JNICLoader;
import java.lang.instrument.ClassFileTransformer;
import java.lang.instrument.IllegalClassFormatException;
import java.security.ProtectionDomain;
import org.objectweb.asm.Opcodes;

@Hi
public class UnirestTransformer
implements ClassFileTransformer,
Opcodes {
    @Override
    public native byte[] transform(ClassLoader var1, String var2, Class<?> var3, ProtectionDomain var4, byte[] var5) throws IllegalClassFormatException;

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        UnirestTransformer.$jnicLoader();
    }
}

