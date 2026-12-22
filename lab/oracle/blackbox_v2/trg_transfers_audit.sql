CREATE OR REPLACE TRIGGER trg_transfers_audit
AFTER INSERT ON transfers
FOR EACH ROW
BEGIN
  pr_audit_transfer(:NEW.id, :NEW.origin, :NEW.amount, :NEW.fee);
END;
