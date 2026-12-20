package com.acme.accounts.security;

import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Configuration;

@Configuration
@ConditionalOnProperty(name = "accounts.sso.enabled", havingValue = "false", matchIfMissing = true)
public class ApiKeyConfig {
}
