CREATE OR ALTER PROCEDURE dbo.usp_transfer_stock
  @origin int, @destination int, @product int, @quantity int, @origin_balance int OUTPUT
AS
BEGIN
  SET NOCOUNT ON;
  DECLARE @available int, @occupied int, @max int, @urg varchar(1);
  IF @quantity IS NULL OR @quantity <= 0
    THROW 50001, 'Invalid quantity', 1;
  IF @origin = @destination
    THROW 50002, 'Origin equals destination', 1;
  SELECT @available = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product;
  IF @available IS NULL OR @available < @quantity
    THROW 50003, 'Insufficient stock at origin', 1;
  SELECT @max = max_units FROM dbo.capacities WHERE warehouse = @destination;
  IF @max IS NULL
    THROW 50004, 'Destination warehouse does not exist', 1;
  SELECT @occupied = ISNULL(SUM(quantity), 0) FROM dbo.stock WHERE warehouse = @destination;
  IF @occupied + @quantity > @max
    THROW 50005, 'Destination capacity exceeded', 1;
  SET @urg = CASE WHEN @quantity >= 100 THEN 'Y' ELSE 'N' END;
  BEGIN TRANSACTION;
  UPDATE dbo.stock SET quantity = quantity - @quantity WHERE warehouse = @origin AND product = @product;
  UPDATE dbo.stock SET quantity = quantity + @quantity WHERE warehouse = @destination AND product = @product;
  IF @@ROWCOUNT = 0
    INSERT INTO dbo.stock (warehouse, product, quantity) VALUES (@destination, @product, @quantity);
  INSERT INTO dbo.stock_transfers (id, origin, destination, product, quantity, urgent)
  VALUES (NEXT VALUE FOR dbo.seq_stock_transfers, @origin, @destination, @product, @quantity, @urg);
  COMMIT TRANSACTION;
  SELECT @origin_balance = quantity FROM dbo.stock WHERE warehouse = @origin AND product = @product;
END
