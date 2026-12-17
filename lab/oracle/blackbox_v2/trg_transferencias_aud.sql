CREATE OR REPLACE TRIGGER trg_transferencias_aud
AFTER INSERT ON transferencias
FOR EACH ROW
BEGIN
  pr_auditar_transferencia(:NEW.id, :NEW.origen, :NEW.monto, :NEW.comision);
END;
