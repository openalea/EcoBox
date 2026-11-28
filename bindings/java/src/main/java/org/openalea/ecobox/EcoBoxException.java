package org.openalea.ecobox;

/** What the specification forbids, or a file that is not EcoBox. */
public class EcoBoxException extends RuntimeException {
    private static final long serialVersionUID = 1L;

    public EcoBoxException(String message) {
        super(message);
    }

    public EcoBoxException(String message, Throwable cause) {
        super(message, cause);
    }
}
