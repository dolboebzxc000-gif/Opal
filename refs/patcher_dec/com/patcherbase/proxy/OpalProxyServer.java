/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  com.google.gson.JsonObject
 *  dev.jnic.LHGrkd.JNICLoader
 *  io.undertow.server.HttpHandler
 *  io.undertow.server.HttpServerExchange
 *  io.undertow.server.handlers.form.FormData
 */
package com.patcherbase.proxy;

import com.google.gson.JsonObject;
import com.patcherbase.Hi;
import com.patcherbase.proxy.ProxyServer;
import dev.jnic.LHGrkd.JNICLoader;
import io.undertow.server.HttpHandler;
import io.undertow.server.HttpServerExchange;
import io.undertow.server.handlers.form.FormData;

@Hi
public class OpalProxyServer
implements ProxyServer,
HttpHandler {
    private JsonObject messages;

    @Override
    public native void startServer() throws Exception;

    public native void handleRequest(HttpServerExchange var1) throws Exception;

    private native String generateHwid();

    private native String request(HttpServerExchange var1, FormData var2);

    public static native /* synthetic */ void $jnicLoader();

    static {
        JNICLoader.init();
        OpalProxyServer.$jnicLoader();
    }
}

